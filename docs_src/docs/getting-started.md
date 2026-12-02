# Getting started

Create a **WPF Application** targeting **.NET 10** on Windows. In Visual Studio's NuGet package manager, enable **Include prerelease** if you're using an alpha release.

Install `Substrate.PresentationFramework`. Add `Substrate.DependencyInjection` if you want to use Substrate's DI integration. The presentation package brings in `Substrate.Core` automatically.

## Open a Substrate window

Add a file called `SubstrateDemo.xaml` to the project and set its **Build Action** to **Page**. This example uses a XAML-only window, so it needs no code-behind.

```xml
<s:SubstrateWindow
    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
    xmlns:s="https://substrate.dev/wpf"
    Title="Hello, Substrate"
    Width="640"
    Height="400">
    <Grid Margin="24">
        <TextBlock Text="Hello from Substrate"
                   HorizontalAlignment="Center"
                   VerticalAlignment="Center" />
    </Grid>
</s:SubstrateWindow>
```

In `App.xaml`, change `StartupUri` to `SubstrateDemo.xaml` and run the app. The window uses Substrate's default style. You can keep the template's `MainWindow` for later or use a code-behind window by deriving its partial class from the same type as the XAML root.

For a larger app, the DI package provides `AddSubstrate()` for registering framework services with your service collection.
