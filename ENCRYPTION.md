# Password-Protected Articles

This site supports automatic build-time encryption for password-protected articles. Write normal Markdown, mark it as encrypted, and the build process handles everything automatically.

## How It Works

1. **Author**: Write normal Markdown with `Encrypted: true` metadata
2. **Build**: `make html` or `make publish` automatically encrypts marked articles
3. **Deploy**: Encrypted articles show password prompt to visitors
4. **Visitor**: Enters password to decrypt content in browser (client-side)

All encryption/decryption happens client-side using CryptoJS AES-256. No server-side processing required.

## Creating a Protected Article

### Step 1: Write Normal Markdown

Create your article in `content/` as you normally would:

```markdown
Title: My Secret Project
Date: 2025-01-16 10:00
Category: Blog
Tags: private
Slug: my-secret
Author: Sam Sulaimanov
Encrypted: true
Summary: A password-protected article about my secret project.

This is my **secret content** with images, code, LaTeX, etc.

## Features

- Normal Markdown formatting
- **Bold**, *italic*, `code`
- Images work after decryption
- LaTeX equations supported
- Code blocks with syntax highlighting

![My secret image](images/secret.jpg)

```python
def secret_function():
    return "This works after decryption!"
```

Everything is encrypted automatically during build!
```

**Key points:**
- Add `Encrypted: true` to metadata
- Write completely normal Markdown (images, LaTeX, code, etc.)
- The `Summary` field is visible without password
- No manual encryption needed!

### Step 2: Set Encryption Password

Create a `.env` file in the project root (if it doesn't exist):

```bash
echo "ENCRYPTION_PASSWORD=your_strong_password" > .env
```

**Important:**
- `.env` is gitignored (never committed)
- Use a strong password
- All encrypted articles use the same password

### Step 3: Build the Site

```bash
make html
# or
make publish
```

The build process automatically:
1. Detects articles with `Encrypted: true`
2. Generates HTML from your Markdown
3. Encrypts the article content
4. Replaces it with a password prompt

### Step 4: Test

```bash
make serve
```

Navigate to your encrypted article and test the password.

## Security Notes

- **Build-time encryption**: Content encrypted during `make html/publish`
- **Client-side decryption**: Browser decrypts with CryptoJS AES-256
- **Static site friendly**: Perfect for GitHub Pages, no backend needed
- **Password strength**: Use strong passwords - encrypted content is in page source
- **Not for highly sensitive data**: Protects casual browsing, not sophisticated attacks
- **.env security**: Never commit `.env` to git

## Technical Implementation

**Encryption:**
- Python script (`encrypt_pelican_output.py`) runs after Pelican build
- Uses PyCryptodome with CryptoJS-compatible AES-256
- Encrypts rendered HTML content (preserves images, LaTeX, code)

**Decryption:**
- CryptoJS loaded from CDN
- Client-side decryption in browser
- MathJax re-triggered after decryption

**Build Integration:**
- Makefile runs encryption script automatically
- Works with `make html`, `make publish`, `make github`

## Example Workflow

```bash
# 1. Create .env with password (one-time setup)
echo "ENCRYPTION_PASSWORD=test123" > .env

# 2. Write normal Markdown article
cat > content/secret-post.md <<EOF
Title: My Secret Post
Date: 2025-01-16
Encrypted: true
Summary: A secret article

This is **secret content** with all Markdown features!

![Secret image](images/secret.jpg)
EOF

# 3. Build site (encryption happens automatically)
make html

# 4. Test locally
make serve

# 5. Deploy
make github
```

## Differences from Manual Encryption

**Old system (manual):**
- Manually encrypt content in browser tool
- Copy encrypted string to metadata
- Can't see/edit encrypted content easily
- Images/LaTeX don't work well

**New system (automatic):**
- Write normal Markdown
- Encryption happens at build time
- Full Markdown support (images, LaTeX, code)
- Easy to edit source files

## Files

**Configuration:**
- `.env` - Password storage (gitignored)
- `.gitignore` - Includes `.env`

**Scripts:**
- `encrypt_pelican_output.py` - Post-processing encryption script

**Build:**
- `Makefile` - Integrated encryption step

**Example:**
- `content/test-encrypted.md` - Example encrypted article (password: test123)

## Limitations

- All encrypted articles share the same password
- No password recovery mechanism
- Encrypted content visible in page source (encrypted)
- Requires CryptoJS CDN availability
- JavaScript must be enabled in visitor's browser
