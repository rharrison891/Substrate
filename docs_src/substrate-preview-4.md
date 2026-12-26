# Substrate 0.1.0-preview.4

**Released 26 December 2026 on NuGet.org.** This preview can change before 1.0.

## Highlights and fixes

- [Overlays](developer-tools.md#position-a-panel) support interactive docking, animated placement previews, resizing and maximise/restore. Scoped notifications, prompts and dialogs let ViewModels ask for input and report outcomes.
- Modal requests now finish on template replacement and shutdown. Subscriber faults no longer strand the modal layer. Prompt focus enters the editor, dialog movement keeps the title reachable and switching consoles detaches the previous focus callback.
- [Developer Console](developer-tools.md#inspect-logs-and-bindings) adds optional logging and live binding inspection. The new `Substrate.Logging` package supplies the in-memory provider.
- [Controls](controls.md#choose-content-with-a-nullable-predicate) gain nullable conditional content, debounced confirmation and checkbox alignment, animation and focus fixes. [Computed properties](notify.md#collection-dependencies) track observable membership.

To install the [logging provider](https://www.nuget.org/packages/Substrate.Logging/{{ substrate }}) directly, run the following in your project directory.

```powershell
dotnet add package Substrate.Logging --version {{ substrate }}
```

## Interface migration

The project owner accepted the expansion of `Substrate.Core.Overlays.IOverlayService` as an intentional preview breaking change. API compatibility checks reported CP0006 for nine additions. No compatibility warnings were suppressed.

Users of the supplied service have no new members to write. Upgrade related Substrate references together. Rebuild third-party implementations, decorators and test doubles with these four events and five methods. These are the added interface declarations.

```csharp
event EventHandler<ToastRequest>? ToastRequested;
event EventHandler<InfoBarRequest>? InfoBarRequested;
event EventHandler? InfoBarHideRequested;
event EventHandler<DialogRequest>? DialogRequested;
void ShowToast(
    string message,
    NotificationSeverity severity = NotificationSeverity.Information,
    string title = "",
    TimeSpan? duration = null);
void ShowInfoBar(
    string message,
    NotificationSeverity severity = NotificationSeverity.Information,
    string title = "");
void HideInfoBar();
Task<DialogResult> ShowDialogAsync(
    string message,
    string title = "",
    DialogButtons buttons = DialogButtons.OK,
    NotificationSeverity severity = NotificationSeverity.None);
Task<string?> ShowPromptAsync(
    string message,
    string title = "",
    string initialValue = "");
```

Forward both asynchronous methods and the shared `DialogRequested` event when wrapping a service. A custom presenter must complete or fail each accepted request. Test dismissal and teardown as well as the affirmative path. See [requests and required template parts](developer-tools.md#notify-and-ask-from-a-viewmodel).

Use one DI scope per window. Navigation stays singleton by default. Choose `services.AddSubstrate(ServiceLifetime.Scoped)` for per-window history. When adopting the built-in log tool, remove equivalent manual provider registrations to avoid duplicate entries and review older direct Microsoft.Extensions logging pins against 11.0.1.

## Limitations

One modal can be active per presenter. Very small hosts can clip dialog bodies. Binding discovery requires a refresh for new controls. Collection tracking excludes item property changes.

## Verification

Coordinated development builds passed 738/738 tests in Debug, 738/738 in Release and 617/617 in the isolated generator run. That totals **2,093 successful executions** across overlapping suites. Builds reported zero compiler warnings or errors. All six development packages and independent consumer configurations passed verification. Online NuGet auditing reported no vulnerabilities. Dashboard iteration 35 passed manual acceptance.

Manual multi-monitor and mixed-DPI testing remains outstanding as a non-blocking preview limitation. Initial independent consumer tests using the public NuGet packages passed.
