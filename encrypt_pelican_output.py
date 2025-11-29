#!/usr/bin/env python3
"""
Post-process Pelican output to encrypt articles marked with Encrypted: true
Uses CryptoJS-compatible AES encryption for client-side decryption
"""
import os
import sys
import json
import base64
import hashlib
from pathlib import Path
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

def load_password():
    """Load encryption password from .env file"""
    env_file = Path(__file__).parent / '.env'
    if not env_file.exists():
        print("ERROR: .env file not found. Please create .env with ENCRYPTION_PASSWORD=your_password")
        sys.exit(1)

    with open(env_file) as f:
        for line in f:
            if line.strip() and not line.startswith('#'):
                if line.startswith('ENCRYPTION_PASSWORD='):
                    password = line.split('=', 1)[1].strip()
                    if password:
                        return password

    print("ERROR: ENCRYPTION_PASSWORD not found in .env file")
    sys.exit(1)

def encrypt_aes_crypto_js(plaintext, password):
    """
    Encrypt using CryptoJS-compatible AES encryption
    Based on CryptoJS.AES.encrypt() format
    """
    plaintext_bytes = plaintext.encode('utf-8')
    password_bytes = password.encode('utf-8')

    # Generate salt (8 bytes)
    salt = get_random_bytes(8)

    # Derive key and IV using EVP_BytesToKey (CryptoJS default)
    # This mimics OpenSSL's key derivation
    key_iv = hashlib.md5(password_bytes + salt).digest()
    key = key_iv

    # Keep deriving until we have 48 bytes (32 for key + 16 for IV)
    while len(key) < 48:
        key_iv = hashlib.md5(key_iv + password_bytes + salt).digest()
        key += key_iv

    aes_key = key[:32]  # AES-256 key
    iv = key[32:48]     # IV for CBC mode

    # Encrypt with AES-256-CBC
    cipher = AES.new(aes_key, AES.MODE_CBC, iv)

    # PKCS7 padding
    pad_len = 16 - (len(plaintext_bytes) % 16)
    padded = plaintext_bytes + bytes([pad_len] * pad_len)

    ciphertext = cipher.encrypt(padded)

    # Format: Salted__<salt><ciphertext>
    salted = b'Salted__' + salt + ciphertext

    # Base64 encode (CryptoJS format)
    return base64.b64encode(salted).decode('utf-8')

def find_encrypted_articles(output_dir):
    """
    Find articles marked with Encrypted: true by checking Pelican's cache
    """
    # Try to load Pelican's cache to find encrypted articles
    cache_file = Path(output_dir).parent / 'cache' / 'ArticlesGenerator-readers'
    encrypted_slugs = []

    # Fallback: scan content directory for Encrypted: true metadata
    content_dir = Path(output_dir).parent / 'content'
    if content_dir.exists():
        for md_file in content_dir.rglob('*.md'):
            with open(md_file, 'r', encoding='utf-8') as f:
                content = f.read()
                # Simple metadata parsing
                if content.startswith('---'):
                    # YAML frontmatter
                    parts = content.split('---', 2)
                    if len(parts) >= 3:
                        metadata = parts[1]
                        if 'encrypted: true' in metadata.lower() or 'encrypted:true' in metadata.lower():
                            # Extract slug or use filename
                            for line in metadata.split('\n'):
                                if line.lower().startswith('slug:'):
                                    slug = line.split(':', 1)[1].strip()
                                    encrypted_slugs.append(slug)
                                    break
                            else:
                                # Use filename as slug
                                encrypted_slugs.append(md_file.stem)
                else:
                    # Standard Pelican metadata
                    lines = content.split('\n')
                    metadata_lines = []
                    for i, line in enumerate(lines):
                        if not line.strip():
                            break
                        metadata_lines.append(line)

                    metadata = '\n'.join(metadata_lines)
                    if 'encrypted: true' in metadata.lower() or 'encrypted:true' in metadata.lower():
                        # Extract slug
                        for line in metadata_lines:
                            if line.lower().startswith('slug:'):
                                slug = line.split(':', 1)[1].strip()
                                encrypted_slugs.append(slug)
                                break
                        else:
                            encrypted_slugs.append(md_file.stem)

    return encrypted_slugs

def encrypt_article(html_path, password):
    """
    Encrypt an article's content and replace HTML with password prompt
    """
    with open(html_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    # Extract article content using string parsing (avoid BeautifulSoup dependency)
    # Find the article content between <article> tags or main content div
    article_start = html_content.find('<article')
    if article_start == -1:
        print(f"Warning: No <article> tag found in {html_path}")
        return

    # Find the end of opening tag
    content_start = html_content.find('>', article_start) + 1
    article_end = html_content.find('</article>', content_start)

    if article_end == -1:
        print(f"Warning: No closing </article> tag found in {html_path}")
        return

    # Extract the content to encrypt
    article_content = html_content[content_start:article_end].strip()

    # Encrypt the content
    encrypted = encrypt_aes_crypto_js(article_content, password)

    # Create the password prompt HTML
    password_prompt = f'''<div id="password-prompt" style="margin: 3em 0; padding: 2em 0; border-top: 1px solid #E0E0E0; border-bottom: 1px solid #E0E0E0;">
    <p style="color: #999; margin: 0 0 1.5em 0; font-size: 0.85em;">This article is password protected.</p>
    <div style="display: flex; gap: 0.5em; align-items: center; flex-wrap: wrap;">
        <input type="password" id="password-input" placeholder="Enter password" style="padding: 0.6em 0.8em; border: 1px solid #E0E0E0; font-size: 1em; font-family: Helvetica, Arial, sans-serif; width: 240px; max-width: 100%; flex: 0 1 auto; box-sizing: border-box; outline: none;" />
        <button onclick="decrypt()" id="decrypt-btn" style="padding: 0.6em 1.2em; background: #000; color: #fff; border: none; cursor: pointer; font-size: 1em; font-family: Helvetica, Arial, sans-serif; transition: background 0.2s;">Unlock</button>
    </div>
    <p id="error-message" style="color: #666; margin: 1em 0 0 0; font-size: 0.85em; display: none;">Incorrect password. Please try again.</p>
</div>

<div id="decrypted-content" style="display: none;"></div>

<style>
#password-input:focus {{
    border-color: #000;
}}
#decrypt-btn:hover {{
    background: #333;
}}
</style>

<script src="https://cdnjs.cloudflare.com/ajax/libs/crypto-js/4.1.1/crypto-js.min.js"></script>
<script>
const encryptedContent = `{encrypted}`;

function decrypt() {{
    const password = document.getElementById('password-input').value;
    const errorMsg = document.getElementById('error-message');

    try {{
        const decrypted = CryptoJS.AES.decrypt(encryptedContent, password).toString(CryptoJS.enc.Utf8);

        if (decrypted) {{
            document.getElementById('password-prompt').style.display = 'none';
            document.getElementById('decrypted-content').innerHTML = decrypted;
            document.getElementById('decrypted-content').style.display = 'block';
            errorMsg.style.display = 'none';

            // Re-trigger MathJax if it exists
            if (window.MathJax) {{
                MathJax.typesetPromise();
            }}
        }} else {{
            errorMsg.style.display = 'block';
        }}
    }} catch (e) {{
        errorMsg.style.display = 'block';
    }}
}}

// Allow Enter key to submit
document.getElementById('password-input').addEventListener('keypress', function(e) {{
    if (e.key === 'Enter') {{
        decrypt();
    }}
}});
</script>'''

    # Replace article content with password prompt
    new_html = html_content[:content_start] + password_prompt + html_content[article_end:]

    # Write back
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(new_html)

    print(f"✓ Encrypted: {html_path.name}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python encrypt_pelican_output.py <output_dir>")
        sys.exit(1)

    output_dir = Path(sys.argv[1])
    if not output_dir.exists():
        print(f"ERROR: Output directory {output_dir} does not exist")
        sys.exit(1)

    # Load password
    password = load_password()

    # Find encrypted articles
    encrypted_slugs = find_encrypted_articles(output_dir)

    if not encrypted_slugs:
        print("No encrypted articles found.")
        return

    print(f"Found {len(encrypted_slugs)} article(s) to encrypt:")
    for slug in encrypted_slugs:
        print(f"  - {slug}")

    # Encrypt each article
    for slug in encrypted_slugs:
        # Try both URL formats: slug.html and slug/index.html
        html_path = output_dir / f"{slug}.html"
        if not html_path.exists():
            html_path = output_dir / slug / "index.html"

        if html_path.exists():
            encrypt_article(html_path, password)
        else:
            print(f"Warning: HTML file not found for slug '{slug}'")

if __name__ == '__main__':
    main()
