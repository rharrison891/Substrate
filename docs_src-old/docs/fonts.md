# Typography

Use standard WPF `FontFamily`, `FontSize` and `FontWeight` properties. The built-in palettes provide `Substrate.FontFamily` (Segoe UI) and `Substrate.FontSize` (14), plus `Substrate.Spacing.Small`, `.Normal`, `.Large` and `Substrate.CornerRadius`.

```xml
<TextBlock xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
           Text="Shared typography"
           FontFamily="{DynamicResource Substrate.FontFamily}"
           FontSize="{DynamicResource Substrate.FontSize}" />
```

These are opt-in resource references, not a guarantee that every native control uses them. Icon fonts are handled separately by the [icon infrastructure](icons.md).
