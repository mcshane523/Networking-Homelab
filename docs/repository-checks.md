# Repository checks

[Portfolio](../README.md) · [Project index](project-index.md) · [Skills map](skills-map.md) · [Validation register](validation-register.md)


From the repository root, run with Python 3.10 or later:

```sh
python3 -B scripts/check_repository.py
python3 -B -m unittest discover -s tests -v
cd projects/applications/homelab-command-center
python3 -B test_database.py
```

The first command checks simple relative Markdown and HTML/CSS references, project index coverage, the declared project count, duplicate HTML IDs, label targets, selected restricted file types and credential-like patterns, and static demo form safeguards. The tests exercise the checker and the inventory app against disposable data. No production connection, credentials, or third-party Python packages are required; Tkinter is needed only to launch the desktop UI.

The [GitHub Actions workflow](../.github/workflows/portfolio-checks.yml) declares read-only repository permissions, a limited runtime, and a pinned checkout action; it does not deploy, hold secrets or modify repository settings. Its runner must have Python available. Check the Actions tab for actual remote results.

Limitations: the offline check is not a general-purpose secrets scanner, Markdown parser, accessibility audit, link availability monitor, or browser test. It does not scan embedded metadata or historical Git objects. Continue visual/OCR review of evidence, independent secret/dependency scans and real acceptance tests. No passing CI status is asserted unless a run has completed.

References: [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use) · [GitHub push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection).
