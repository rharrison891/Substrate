# Overlays and developer tools

SubstrateWindow can host movable, resizable overlays. The optional DeveloperTools package adds an extensible developer console.

```xml
<s:SubstrateWindow xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
                   xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
                   xmlns:s="https://substrate.dev/wpf">
    <s:SubstrateWindow.OverlayItems>
        <s:SubstrateDockableControl Title="Details" Bounds="24,24,300,180"
                                    Visibility="Collapsed">
            <TextBlock Text="Details about the selected item" />
        </s:SubstrateDockableControl>
    </s:SubstrateWindow.OverlayItems>
    <Grid />
</s:SubstrateWindow>
```

Add overlays through `OverlayItems` or `RegisterOverlay`. The window attaches
them to `PART_OverlayPresenter` when its template applies. Once attached, use
`ShowOverlay<T>()`, `HideOverlay<T>()` and `ToggleOverlay<T>()`. For DI, use one
scope per window. Resolve the window from that scope and dispose the scope
after the window closes.

```csharp
using Substrate.Core.Overlays;
using Substrate.PresentationFramework.Controls;

public sealed class InspectorOverlay : SubstrateDockableControl
{
    public InspectorOverlay()
    {
        Title = "Inspector";
        Hide();
    }
}

public sealed class ShellWindow : SubstrateWindow
{
    public ShellWindow(IOverlayService service, IEnumerable<IOverlayable> overlays,
                       IDeveloperConsole? console = null)
        : base(service, overlays, console)
    {
#if DEBUG
        SetCurrentValue(CanShowDevConsoleProperty, console is not null);
#endif
    }
}
```

```csharp
services.AddSubstrate()
    .AddSubstrateOverlay<InspectorOverlay>()
    .AddTransient<ShellWindow>();
using var provider = services.BuildServiceProvider(new ServiceProviderOptions
{
    ValidateScopes = true,
    ValidateOnBuild = true
});
using var scope = provider.CreateScope();
var window = scope.ServiceProvider.GetRequiredService<ShellWindow>();
Application.Current.Run(window);
```

Add `Substrate.DeveloperTools` as a Debug-only package reference if Release
should omit the console assembly. In Debug startup code, import
`Substrate.DeveloperTools.DependencyInjection` and call
`services.AddSubstrateDeveloperTools().AddDeveloperTool<StatusTool>()`
before building the provider. Compile tool implementations only for Debug.
The Release framework package defaults `CanShowDevConsole` to `false`, even
when the application itself is built in Debug. The window above opts in when
DI supplies a console, which enables F12.

```csharp
using System.Windows;
using System.Windows.Controls;
using Substrate.DeveloperTools.Providers;
using Substrate.PresentationFramework.Icons;

public sealed class StatusTool : IDeveloperToolProvider
{
    public string Name => "Status";
    public string Description => "Current application status";
    public string Category => "Runtime";
    public IconDescriptor Icon => IconFonts.Material.Computer;
    public int Order => 0;
    public FrameworkElement CreateView() => new TextBlock { Text = "Ready" };
}
```

Install the optional tools package with a Debug-only reference if you want to omit it from Release builds:

```xml
<ItemGroup Condition="'$(Configuration)' == 'Debug'">
    <PackageReference Include="Substrate.DeveloperTools" Version="0.1.0-preview.2" />
</ItemGroup>
```

Keep console-specific registrations and providers inside Debug-only compilation guards. See [dependency injection](dependency-injection.md) for service setup.
