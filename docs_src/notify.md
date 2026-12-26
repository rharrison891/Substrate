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

## Collection dependencies

In Substrate Preview.4, use the existing registration syntax with a collection property name. No handwritten `CollectionChanged` handler is needed.

```csharp
using System.Collections.ObjectModel;
using Substrate.Core;

public sealed class MainViewModel : SubstrateObject
{
    public static readonly ComputedProperty HasItemsProperty =
        ObservableProperty.RegisterComputed<MainViewModel>([nameof(Items)]);

    public ObservableCollection<string> Items { get; } = [];
    public bool HasItems => Items.Count > 0;
}
```

```xml
<s:SubstrateConditionalControl xmlns:s="https://substrate.dev/wpf"
                               Predicate="{Binding HasItems}"
                               TrueContent="Results available"
                               FalseContent="No results" />
```

With `MainViewModel` as the DataContext, call `Items.Add("first")` and then `Items.Clear()`. The [conditional control](controls.md#choose-content-with-a-nullable-predicate) switches branches on each change.

Core begins observing getter-only sources when the first `PropertyChanged` listener subscribes. Add, remove, replace, move and reset on an `INotifyCollectionChanged` source notify dependent names once per event, even if the computed value stays equal. Membership changes leave the collection property itself unchanged. For a replaceable property using `Get` and `Set`, assigning a different collection updates subscriptions and notifies the source before dependants. The old collection stops driving that dependency. Changes to individual item properties require separate observation.
