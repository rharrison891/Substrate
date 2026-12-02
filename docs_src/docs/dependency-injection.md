# Dependency injection

The optional `Substrate.DependencyInjection` package integrates Microsoft.Extensions.DependencyInjection without making Core or PresentationFramework depend on the container.

```csharp
using Microsoft.Extensions.DependencyInjection;
using Substrate.DependencyInjection;

var services = new ServiceCollection();
services.AddSubstrate();
services.AddSingleton<MainViewModel>();
services.AddSingleton<MainWindow>();
```

`AddSubstrate()` currently delegates to `AddSubstrateNavigation()`. It registers singleton `IViewModelFactory` and `INavigationService` using TryAddSingleton. The DI factory uses ActivatorUtilities.CreateInstance to construct destination ViewModels with injected dependencies; registering every destination type is not necessary.

Keep asynchronous initialisation outside DI factories. Resolve the main ViewModel, show the window and await its initial navigation at the application startup boundary. Dispose the root provider on application exit. See [Getting started](getting-started.md) for the full startup code.

The default navigation service is a singleton. For multiple independent hosts, supply distinct navigation service instances. The current factory creates ViewModels rather than resolving registered ViewModel lifetimes; do not assume container ownership or automatic disposal of those instances. Scoped navigation lifetime policy is future work.
