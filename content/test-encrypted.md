Title: Test Encrypted Article
Date: 2025-01-16 12:00
Category: Blog
Tags: test, encryption
Slug: test-encrypted
Author: Sam Sulaimanov
Status: hidden
Encrypted: true
Summary: A password-protected test article. Password: test123

This is a **secret test article** that demonstrates the build-time encryption system!

## Features Tested

This encrypted article includes:

- **Bold** and *italic* text
- Lists and formatting
- Code blocks
- Images
- Mathematical equations (if MathJax is loaded)

## Code Example

```python
def encrypt_article(content, password):
    """Encrypt content using AES-256"""
    encrypted = AES.encrypt(content, password)
    return encrypted
```

## Image Test

Here's an image that should display after decryption:

![Bearing failure animation](images/exp1_b3_animation.gif)

The animation above shows bearing degradation over time.

## LaTeX Math Examples

Inline math: The equation $E = mc^2$ represents energy-mass equivalence.

Display math equation:

$$
\frac{\partial u}{\partial t} = \alpha \nabla^2 u
$$

Another example with the Fourier transform:

$$
F(\omega) = \int_{-\infty}^{\infty} f(t) e^{-i\omega t} dt
$$

Matrix notation:

$$
\begin{bmatrix}
a & b \\
c & d
\end{bmatrix}
\begin{bmatrix}
x \\
y
\end{bmatrix}
=
\begin{bmatrix}
ax + by \\
cx + dy
\end{bmatrix}
$$

## Hidden Content

This entire article is written in normal Markdown. During the build process (`make html` or `make publish`), the encryption script automatically:

1. Detects articles with `Encrypted: true` metadata
2. Reads the generated HTML
3. Encrypts the article content
4. Replaces it with a password prompt

The visitor enters the password and the content is decrypted client-side using CryptoJS.

## Why This Matters

- **Simple authoring**: Write normal Markdown, no manual encryption
- **Build-time processing**: Encryption happens automatically
- **Full content support**: Images, LaTeX, code blocks all work
- **Client-side decryption**: No server-side processing needed

Enter password **test123** to decrypt this article!
