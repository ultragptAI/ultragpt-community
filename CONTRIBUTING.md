# Contributing to UltraGPT on GitHub

Thanks for helping improve UltraGPT. This guide applies to every public repository in the [ultragptAI](https://github.com/ultragptAI) organization unless a repository has its own `CONTRIBUTING.md`.

## Where things go

| You want to… | Go to |
| --- | --- |
| Report a reproducible bug in the app, API or developer portal | [ultragpt-community issues](https://github.com/ultragptAI/ultragpt-community/issues/new/choose) |
| Suggest a feature or integration | [ultragpt-community issues](https://github.com/ultragptAI/ultragpt-community/issues/new/choose) |
| Ask a question or share what you built | [ultragpt-community discussions](https://github.com/ultragptAI/ultragpt-community/discussions) |
| Fix or add a code example | [ultragpt-examples](https://github.com/ultragptAI/ultragpt-examples) |
| Fix API documentation | [ultragpt-api](https://github.com/ultragptAI/ultragpt-api) |
| Get help with your account or billing | [Developer support](https://developers.ultragpt.pro/support) (private) |
| Report a security vulnerability | [SECURITY.md](SECURITY.md) (private — never a public issue) |

## Good issues

- Search existing issues and discussions first.
- One problem per issue, with steps to reproduce, expected and actual behaviour.
- Include the product area, environment (browser, OS, SDK and version) and, for API problems, the `x-ultragpt-generation-id` response header and the time of the request.
- **Remove secrets.** No API keys, tokens, `.env` files, personal data, customer data or full prompts that contain private information — in text or screenshots.

## Pull requests

1. For anything larger than a typo, open an issue first so we can agree on the approach.
2. Keep changes focused, and follow the repository's own contributing guide and checks.
3. Verify technical claims against the [documentation](https://developers.ultragpt.pro/docs) and the [OpenAPI specification](https://developers.ultragpt.pro/openapi.json). Don't document endpoints, parameters, model IDs or prices that aren't published.
4. Describe how you validated the change. Automated checks must never make billed API requests.
5. Fill in the pull request template.

## Licensing

Contributions are subject to each repository's published license, if any. Where no license is present, ask the maintainers before reusing or contributing code.

## Conduct

Everyone participating is expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
