# Observable objects and ViewModels

`SubstrateObject` in `Substrate.Core` implements `INotifyPropertyChanged` with per-instance value storage. No backing field or explicit property name is needed.

```csharp
using Substrate.Core;

public class Customer : SubstrateObject
{
    public string? Name { get => Get<string?>(); set => Set(value); }
}
```

Unregistered properties default to `default(T)`. `Set` checks equality before notifying. Register metadata when a default or callback is needed:

```csharp
public class Counter : SubstrateObject
{
    public static readonly ObservableProperty<int> CountProperty =
        ObservableProperty.Register<int, Counter>(defaultValue: 1,
            validate: value => value >= 0);

    public int Count { get => Get<int>(); set => Set(value); }
}
```

Registration supports changing, changed, coerce and validate delegates, or convention-based callbacks selected by `PropertyCallbacks`. Metadata is shared by type; values are not. Objects are intended for single-threaded use. For navigation-aware ViewModels derive from `Substrate.Core.Services.SubstrateViewModel`, which adds asynchronous lifecycle methods without referencing WPF.
