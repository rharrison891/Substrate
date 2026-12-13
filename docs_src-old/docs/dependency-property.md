# Dependency properties

The registration helper uses native WPF dependency properties; WPF owns the values, bindings, styles, triggers and animations. Substrate only maintains owner/name lookup metadata.

```csharp
using System.Windows;
using Substrate.PresentationFramework.Controls;
using Substrate.PresentationFramework.Properties;

public class StatusButton : SubstrateButton
{
    public static readonly DependencyProperty StatusProperty =
        Property.Register<string, StatusButton>(defaultValue: "Ready");

    public string Status { get => Get<string>(); set => Set(value); }
}
```

The `Property` suffix is removed from the registration name. Generated control bases expose protected `Get<T>()` and `Set(value)` helpers. For other DependencyObject subclasses use `Property.Get<T>(this)` and `Property.Set(this, value)`.

## Callbacks and metadata

`Register` accepts `changed`, `coerce`, `validate` and `FrameworkPropertyMetadataOptions` flags. Alternatively use `callbacks: PropertyCallbacks.Changed` (from `Substrate.Core`) with an instance method `void OnStatusChanged(string oldValue, string newValue)`. Coercion uses `T OnStatusCoerce(T value)`; validation uses `static bool OnStatusValidate(T value)`. Do not supply the same callback twice. `Changing` is for observable properties, not WPF dependency properties.

For read-only properties use `RegisterReadOnly<T, TOwner>`, keep the returned `DependencyPropertyKey` private and expose only its `DependencyProperty`. Update via the key. Use native `SetCurrentValue` when preserving an existing binding or value source is important.
