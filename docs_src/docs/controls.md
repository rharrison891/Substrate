# Controls and windows

Substrate control classes extend native WPF controls rather than replacing the WPF property or event system. Use the `https://substrate.dev/wpf` XAML namespace for controls.

```xml
<s:SubstrateButton xmlns:s="https://substrate.dev/wpf"
                   Content="Save" Padding="12,6" />
```

Generated controls expose additional properties and event-to-command members according to generation rules. The initial default styles are intentionally lightweight; not every added visual property is consumed by every native template yet.

## Window chrome

`SubstrateWindow` provides custom title bar chrome and system window commands. Set `ShowThemeSwitch="True"` to expose the registered themes. `LeftTitleBarContent`, `RightTitleBarContent` and their corresponding `ContentTemplate` properties allow application-specific title bar content.

```xml
<s:SubstrateWindow xmlns:s="https://substrate.dev/wpf" ShowThemeSwitch="True">
    <s:SubstrateWindow.RightTitleBarContent>
        <TextBlock xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation" Text="Preview" />
    </s:SubstrateWindow.RightTitleBarContent>
</s:SubstrateWindow>
```

Use [IconButton and IconBlock](icons.md) for glyphs, and [SubstrateNavigationHost](navigation.md) for ViewModel-driven content. Native WPF controls remain usable alongside Substrate controls.
