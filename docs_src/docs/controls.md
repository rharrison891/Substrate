# Controls and windows

Substrate control classes extend native WPF controls rather than replacing the WPF property or event system. Use the `https://substrate.dev/wpf` XAML namespace for controls.

```xml
<s:SubstrateButton xmlns:s="https://substrate.dev/wpf"
                   Content="Save" Padding="12,6" />
```

Generated controls expose additional properties and event-to-command members according to generation rules. Some controls retain native templates; not every added appearance property is consumed by every template. Native WPF controls remain usable alongside Substrate controls.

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

## Modern editors and content

### Bind an editor and a command

```xml
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        xmlns:s="https://substrate.dev/wpf"
        Title="Search">
    <StackPanel Margin="16">
        <s:SubstrateModernTextBox
            AutomationProperties.Name="Search query"
            Placeholder="Search"
            LeadingIcon="{s:Material Icon=Search}"
            ShowClearButton="True"
            Text="{Binding Query, UpdateSourceTrigger=PropertyChanged}" />
        <s:SubstrateButton Content="_Search" Command="{Binding SearchCommand}" />
    </StackPanel>
</Window>
```

In `ModernTextEditMode.Deferred`, bind the committed model value to
`CommittedText` and use `Text` as the edit buffer. `ConfirmEdit()` writes the
buffer to the committed binding. `CancelEdit()` restores the committed value.
In integer or decimal mode, bind `NumericValue` when the model stores a
`decimal?`. `PendingNumericValue`, `IsNumericValid`, and `NumericError`
describe the current edit. Use `Minimum`, `Maximum`, `Increment`,
`DecimalPlaces`, and `ShowSpinButtons` to configure numeric input.
Choose one authoritative committed binding for deferred numeric edits.
Two independent WPF source updates cannot be committed atomically.

Use `SubstrateLabelledContent` to wrap an editor with a label, and `SubstrateClock` for time display. Labelled content preserves normal WPF DataContext inheritance. See [commands](commands.md) for the view model pattern and [overlays](developer-tools.md) for dockable content.
