# Security policy

## Reporting a vulnerability

**Please do not report security vulnerabilities through public GitHub issues, discussions or pull requests.**

Email **support@ultragpt.pro** with **"Security"** in the subject line, including:

- a description of the issue and its expected impact;
- steps to reproduce;
- the account email or user ID you tested with.

The official [vulnerability disclosure policy](https://ultragpt.pro/security#disclosure) describes scope, safe harbour, response times and rewards, and takes precedence over this file. Our machine-readable contact is published at [`/.well-known/security.txt`](https://ultragpt.pro/.well-known/security.txt).

### Rules of engagement

- Test only with accounts and keys you control. Do not access, modify or delete other users' data.
- No denial-of-service or load testing, spam, social engineering or physical attacks.
- Give us reasonable time to fix the issue before any public disclosure, as described in the disclosure policy.

## Leaked API key or suspicious usage

1. Revoke or rotate the key immediately in the [developer portal](https://developers.ultragpt.pro/). A revoked key stops working at once.
2. Review recent usage for anything you don't recognise.
3. If the key was committed to a repository, remove it from the history — a new commit that deletes it is not enough.
4. Contact [developer support](https://developers.ultragpt.pro/support) if you see charges you did not make.

## Scope of these repositories

The public repositories in this organization contain documentation, examples and community templates. They do not contain UltraGPT's product source code. Vulnerabilities in the UltraGPT service itself should still be reported through the process above.
