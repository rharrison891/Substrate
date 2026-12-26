# Dependency injection

Use `AddSubstrateNavigation()` alone for navigation or
`AddSubstrateOverlays()` alone for an overlay registry. Resolve window
dependencies from a window scope. The window's parameterless constructor
needs no services. For injection, pass the overlay service, overlay
enumeration and optional console through the base constructor.

`AddSubstrate()` registers a navigation service, a DI-aware view-model factory
and a scoped overlay service. The navigation service and its factory default
to singletons, with one presenter per service. To create an independent
navigation stack for each scope, register the scoped services first.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Substrate.Core.Services;
using Substrate.DependencyInjection;
using Substrate.DependencyInjection.Services;

services.AddScoped<IViewModelFactory, ServiceProviderViewModelFactory>();
services.AddScoped<INavigationService, NavigationService>();
services.AddSubstrate();
```

In [Substrate Preview.4](substrate-preview-4.md), replace those three registration calls with `services.AddSubstrate(ServiceLifetime.Scoped);` for the same per-window navigation lifetime. Resolve the window and its ViewModels in the same scope for [notifications and dialogs](developer-tools.md#notify-and-ask-from-a-viewmodel).

Resolve a separate service for each concurrent navigation host. Assign it
through the host's `NavigationService` dependency property. Define implicit
WPF data templates for the destination view-model types. In this fragment,
`local` maps to the CLR namespace containing the view and view model.

```xml
<Window.Resources>
    <DataTemplate DataType="{x:Type local:ResultsViewModel}">
        <local:ResultsView />
    </DataTemplate>
</Window.Resources>
<s:SubstrateNavigationHost NavigationService="{Binding Navigation}"
                          Transition="Fade" />
```

Call `await navigation.NavigateToAsync<ResultsViewModel>(query)`. The
factory supplies its constructor dependencies. Override
`OnNavigatedToAsync(object? parameter)` to receive the query, and
`CanNavigateFromAsync()` to veto leaving a view. Await back, forward,
refresh, and replace operations as well. Use distinct service instances
when nesting navigation hosts.

Invoke navigation on the UI dispatcher when a presenter is attached. Await
transitions without blocking that dispatcher. Put implicit data templates
on the host, containing window or application before navigation. The nearest
matching template wins for the same data type. Leave the host's Content to
the service. The surrounding DataContext remains the shell's, while a data
template sees the destination instance. Do not set the view's DataContext
to a second view model. To navigate an existing object, pass it directly to
`NavigateToAsync(instance)`.

Registered destinations follow their DI lifetimes. Use scoped registrations
for a shared editor in one window, or transient for a fresh view model on
each new navigation. Unregistered destinations use constructor activation.
History holds references. Back, forward and refresh reuse instances. Replace
discards the current entry and forward history. Navigation never disposes
view models. Dispose the DI scope when its window closes and manage externally
created objects yourself. Register disposable models so DI tracks them.
