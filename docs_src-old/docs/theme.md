# Themes

Seven palettes ship with the framework: Default, Light, Dark, Spring, Summer, Autumn and Winter.

```csharp
using Substrate.PresentationFramework.Themes;

ThemeManager.Initialize(Theme.Dark); // during application startup
ThemeManager.Apply(Theme.Summer);    // later, on the UI thread
```

`ThemeManager` replaces its own merged dictionary, leaving unrelated application dictionaries in place. `Themes` exposes the registered collection; `CurrentTheme` and `ThemeChanged` provide current state and change notification. `Reset()` restores Default. Unsubscribe from the static event when a listener is no longer needed.

## Theme-aware XAML

```xml
<Border xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        Background="{DynamicResource Substrate.Brush.Surface}"
        BorderBrush="{DynamicResource Substrate.Brush.Border}"
        BorderThickness="1"
        CornerRadius="{DynamicResource Substrate.CornerRadius}"
        Padding="{DynamicResource Substrate.Spacing.Large}">
    <TextBlock Text="Theme-aware content"
               Foreground="{DynamicResource Substrate.Brush.Foreground}" />
</Border>
```

Both `Substrate.Color.*` and `Substrate.Brush.*` keys are provided for Primary, Secondary, Accent, Background, Surface, Foreground, MutedForeground, Border, Hover, Pressed, Selection, SelectionForeground, Focus, Disabled, DisabledForeground, Success, Warning, Error and Information. Shared spacing, corner radius and typography keys are also available.

## Custom palettes

Create a WPF ResourceDictionary with the same resource keys and types as a built-in palette. Include optional metadata keys `Theme.DisplayName`, `Theme.Description`, `Theme.Author` and `Theme.Icon` (an IconDescriptor). Register a unique name and a dictionary URI on the application UI thread:

```csharp
var theme = new Theme("Ocean", new Uri(
    "pack://application:,,,/SubstrateDemo;component/Themes/Ocean.xaml"));
ThemeManager.Register(theme);
ThemeManager.Apply(theme);
```

Use your actual assembly name and dictionary path. The title bar selector uses registered theme metadata. Animated palette transitions are planned, not part of the current alpha.
