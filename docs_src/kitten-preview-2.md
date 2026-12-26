# Kitten.V 0.1.0-preview.2

**Released 26 December 2026 on NuGet.org.** Preview APIs may change before 1.0.

## Highlights and fixes

Inline custom DataTemplates could display the right object at runtime while Preview.1 omitted properties or commands. Preview.2 retains the content assignment, checks the matching template property and plans members on the current or nested model. Compatible CLR type hints can identify the owner. Existing handwritten members retain precedence.

See [before and after examples and technical specification](template-contexts.md) for title bars, conditional content and third-party controls.

## Compatibility and migration

No public API removal was identified. Generated output can change. Rebuild with the matching [Substrate Core preview](substrate-preview-4.md), review newly generated partial members and implement command hooks where required. Keep existing typed properties. Check that content actually supplies the intended runtime object and review diagnostics before adding manual workarounds. Kitten.V requires Substrate.Core {{ substrate }}.

## Limitations

Shared resource templates, dynamic selectors and ambiguous assignments cannot reliably establish ownership through this convention. Use explicit members for runtime-only contexts. The [WPF consumer requirements](limitations.md) still apply.

## Verification

Coordinated development builds passed 738/738 tests in Debug, 738/738 in Release and 617/617 in the isolated generator run. That totals **2,093 successful executions** across overlapping suites. Builds reported zero compiler warnings or errors. All six development packages and independent consumer configurations passed verification. Online NuGet auditing reported no vulnerabilities. Dashboard iteration 35 passed manual acceptance.

Manual multi-monitor and mixed-DPI testing remains outstanding as a non-blocking preview limitation. Initial independent consumer tests using the public NuGet packages passed.
