# ViewModel-first navigation

`INavigationService` and `SubstrateViewModel` live in `Substrate.Core.Services`. The service is independent of WPF. The presentation package supplies `SubstrateNavigationHost`, which presents the current ViewModel through standard implicit DataTemplates.

```xml
<s:SubstrateNavigationHost xmlns:s="https://substrate.dev/wpf"
    NavigationService="{Binding Navigation}"
    Transition="FadeSlideLeft" TransitionDuration="0:0:0.2"
    TransitionDistance="50" />
```

```csharp
await Navigation.NavigateToAsync<CustomerViewModel>(customerId);
await Navigation.GoBackAsync();
await Navigation.GoForwardAsync();
await Navigation.RefreshAsync();
await Navigation.ReplaceAsync<HomeViewModel>();
```

Navigation methods return `Task<bool>`: false indicates a rejected or unavailable operation (including an already-running navigation). Exceptions propagate. Await navigation rather than discarding tasks in constructors.

## Lifecycle

Override these methods on `SubstrateViewModel`:

| Method | Purpose |
| --- | --- |
| CanNavigateFromAsync | Return false to prevent leaving |
| OnNavigatingFromAsync | Prepare to leave |
| OnNavigatedFromAsync | Respond after current entry changes |
| OnNavigatedToAsync(object? parameter) | Initialise or refresh the destination |

```csharp
public override Task<bool> CanNavigateFromAsync()
    => Task.FromResult(!HasUnsavedChanges);
```

History retains ViewModel instances and parameter references. Back and Forward revisit entries; new navigation clears forward history. Replace does not add the outgoing entry to history; Refresh revisits the current entry. `ClearHistory()` clears both stacks. `NavigationService.MaxHistoryEntries` defaults to 50 per stack. A failed lifecycle or presentation operation restores the previous current entry, but cannot undo arbitrary application side effects.

## Presentation

Transitions: None, Fade, SlideLeft/Right/Up/Down, FadeSlideLeft/Right/Up/Down and Zoom. Duration applies per outgoing/incoming phase. The host attaches as a presenter; use one attached host per service and separate service instances for independent regions. Navigation is intended for a single owning thread. Use separate navigation services per independent host and manage externally created ViewModel lifetimes explicitly. See [dependency injection](dependency-injection.md) for scoped registration.

Use `new NavigationService()` for parameterless ViewModels without DI, or [register the DI integration](dependency-injection.md) for constructor dependencies. See the complete [Getting started](getting-started.md) example.
