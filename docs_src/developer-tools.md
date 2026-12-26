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
    <PackageReference Include="Substrate.DeveloperTools" Version="{{ current }}" />
</ItemGroup>
```

Keep console-specific registrations and providers inside Debug-only compilation guards. See [dependency injection](dependency-injection.md) for service setup.

## Substrate Preview.4

### Position a panel

Enable `CanMove` and `CanResize` to drag the title bar and resize the floating panel. With `CanMaximize` enabled, double-click the title bar or call `ToggleMaximize()` to fill the presenter and again to restore. With `CanDock` enabled, drag a floating panel towards a presenter edge. The animated preview shows the proposed placement. Release there to dock, or move away before releasing. Resize a docked panel using the edge facing the workspace.

### Notify and ask from a ViewModel

Resolve the ViewModel and window in the same scope. The supplied `IOverlayService` routes requests to that window. Wait for its template to attach. The ViewModel needs no window, visual control or dispatcher reference.

`ShowToast` displays a temporary message. Use the InfoBar for a condition that persists until cleared.

```csharp
using Substrate.Core.Overlays;

public sealed class ConnectionViewModel(IOverlayService overlays)
{
    public void Disconnected() =>
        overlays.ShowInfoBar("Waiting for network", NotificationSeverity.Warning);

    public void Reconnected()
    {
        overlays.HideInfoBar();
        overlays.ShowToast("Back online", NotificationSeverity.Success,
                           duration: TimeSpan.FromSeconds(3));
    }
}
```

Prompt for a name, confirm it and report the outcome. Only an explicit Yes changes the selection. This example treats an unavailable presenter like a cancelled operation.

```csharp
using Substrate.Core.Overlays;
using System.Threading.Tasks;

public sealed class SelectionViewModel(IOverlayService overlays)
{
    public string SelectedName { get; private set; } = "";

    public async Task SelectAsync()
    {
        var name = await overlays.ShowPromptAsync("Enter a name", "Select", SelectedName);
        if (!string.IsNullOrWhiteSpace(name) &&
            await overlays.ShowDialogAsync($"Select {name}?", "Confirm",
                DialogButtons.YesNoCancel) == DialogResult.Yes)
        {
            SelectedName = name;
            overlays.ShowToast($"Selected {name}", NotificationSeverity.Success);
            return;
        }

        overlays.ShowToast("Selection cancelled");
    }
}
```

| `DialogButtons` | Button results (`DialogResult`) |
| --- | --- |
| `OK` (default) | `OK` |
| `OKCancel` | `OK`, `Cancel` |
| `YesNo` | `Yes`, `No` |
| `YesNoCancel` | `Yes`, `No`, `Cancel` |

The stock modal layer disables the underlying UI and cycles Tab and Shift+Tab within the layer. Focus enters the prompt editor or a button, preferring No for Yes/No choices. Enter in the prompt submits the text, including an empty string. Escape, closing the dialog or window, template replacement and dispatcher shutdown cancel an active request (`Cancel` or a null prompt). A missing presenter or a second simultaneous request returns `None` or null. Await each step before opening the next.

Custom window templates need `PART_ToastHost`, `PART_InfoBarHost`, `PART_ModalLayer` and `PART_ModalPresenter` for these features. Retain the stock focus cycle and disabled underlay. See the [interface migration](substrate-preview-4.md#interface-migration).

### Inspect logs and bindings

In the startup example above, replace the optional console registration with the following before building the provider. Either tool can be omitted. Import `Microsoft.Extensions.DependencyInjection`, `Microsoft.Extensions.Logging` and `Substrate.DeveloperTools.DependencyInjection` in Debug.

```csharp
#if DEBUG
services.AddSubstrateDeveloperTools()
        .AddSubstrateLogTool()
        .AddSubstrateBindingTool();

services.AddLogging(builder =>
    builder.AddFilter<Substrate.Logging.LoggerProvider>(LogLevel.Trace));
#endif
```

Inject `ILogger<T>` and write messages through Microsoft.Extensions.Logging. The optional provider filter above lowers the default Information threshold. In the console, toggle Trace, Debug, Information, Warning, Error and Critical independently. These display filters cannot recover events excluded by the provider. Keep regular logging registered separately if Release also needs it.

Open **Binding Explorer** with the console visible. Pick a numbered view, DataContext or source instance to distinguish objects of the same type. Compare the live source path and value with the target property, value and status. Enable **Errors only**, select a row and copy its diagnostic details for a report. Review values for sensitive data before sharing.

Discovery walks visible windows on the UI dispatcher, excluding the console. Click **Refresh** after adding controls. While visible, the tool samples discovered bindings once a second at background dispatcher priority and skips rebuilding unchanged rows. Hiding it stops sampling and clears the inspection. Discovery and sampling cost grow with the visual tree and binding count. Unrealised controls and other dispatchers are outside the scan. Unavailable values and changes between samples can limit diagnosis.
