# Getting started

Build a themed WPF application with two navigable views. No framework source checkout, generator or manual framework resource imports are required.

## 1. Create a project

Use Visual Studio with the .NET desktop development workload and .NET 10 SDK. Create a **WPF Application** (not WPF Application (.NET Framework)) named `SubstrateDemo`, targeting `net10.0-windows`.

Install from NuGet.org. In Visual Studio, select nuget.org and enable **Include prerelease**.

```powershell
dotnet add package Substrate.PresentationFramework --version 0.1.0-preview.2
dotnet add package Substrate.DependencyInjection --version 0.1.0-preview.2
```

The second package is used by this tutorial and is optional for applications not using DI. Both reference `Substrate.Core` transitively.

## 2. Create the shell

Replace `MainWindow.xaml`:

```xml
<s:SubstrateWindow x:Class="SubstrateDemo.MainWindow"
    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
    xmlns:s="https://substrate.dev/wpf"
    Title="Substrate Demo" Width="800" Height="450"
    ShowThemeSwitch="True"
    Background="{DynamicResource Substrate.Brush.Background}"
    Foreground="{DynamicResource Substrate.Brush.Foreground}">
    <DockPanel Margin="16">
        <StackPanel DockPanel.Dock="Top" Orientation="Horizontal" Margin="0,0,0,12">
            <s:SubstrateButton Content="Home" Click="Home_Click" Padding="12,6" />
            <s:SubstrateButton Content="Settings" Click="Settings_Click" Padding="12,6" Margin="8,0,0,0" />
            <s:SubstrateButton Content="Back" Click="Back_Click" Padding="12,6" Margin="8,0,0,0" />
        </StackPanel>
        <s:SubstrateNavigationHost NavigationService="{Binding Navigation}"
                                   Transition="FadeSlideLeft" />
    </DockPanel>
</s:SubstrateWindow>
```

Replace `MainWindow.xaml.cs`:

```csharp
using System.Windows;
using Substrate.PresentationFramework.Controls;

namespace SubstrateDemo;

public partial class MainWindow : SubstrateWindow
{
    private readonly MainViewModel _viewModel;

    public MainWindow(MainViewModel viewModel)
    {
        InitializeComponent();
        DataContext = _viewModel = viewModel;
    }

    private async void Home_Click(object sender, RoutedEventArgs e)
        => await _viewModel.Navigation.NavigateToAsync<HomeViewModel>();

    private async void Settings_Click(object sender, RoutedEventArgs e)
        => await _viewModel.Navigation.NavigateToAsync<SettingsViewModel>();

    private async void Back_Click(object sender, RoutedEventArgs e)
        => await _viewModel.Navigation.GoBackAsync();
}
```

These small event handlers keep the first example focused on navigation. Production applications can use commands and handle navigation failures at the UI boundary.

## 3. Add ViewModels

Create `ViewModels.cs`:

```csharp
using Substrate.Core;
using Substrate.Core.Services;

namespace SubstrateDemo;

public class MainViewModel(INavigationService navigation) : SubstrateObject
{
    public INavigationService Navigation { get; } = navigation;
    public Task InitializeAsync() => Navigation.NavigateToAsync<HomeViewModel>();
}

public class HomeViewModel : SubstrateViewModel
{
    public string Message { get; } = "Hello from Substrate!";
}

public class SettingsViewModel : SubstrateViewModel
{
    public string DisplayName
    {
        get => Get<string>();
        set => Set(value);
    }

    public SettingsViewModel() => DisplayName = "Developer";
}
```

## 4. Map ViewModels to views

Replace `App.xaml`. Do not retain `StartupUri`: DI will construct the main window. Implicit DataTemplates are ordinary WPF resources, not framework registration tables.

```xml
<Application x:Class="SubstrateDemo.App"
    xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
    xmlns:local="clr-namespace:SubstrateDemo">
    <Application.Resources>
        <DataTemplate DataType="{x:Type local:HomeViewModel}">
            <TextBlock Text="{Binding Message}" FontSize="24" />
        </DataTemplate>
        <DataTemplate DataType="{x:Type local:SettingsViewModel}">
            <StackPanel>
                <TextBlock Text="Display name" />
                <TextBox Text="{Binding DisplayName, UpdateSourceTrigger=PropertyChanged}" />
                <TextBlock Text="{Binding DisplayName}" Margin="0,8,0,0" />
            </StackPanel>
        </DataTemplate>
    </Application.Resources>
</Application>
```

## 5. Initialise the application

Replace `App.xaml.cs`:

```csharp
using System.Windows;
using Microsoft.Extensions.DependencyInjection;
using Substrate.DependencyInjection;
using Substrate.PresentationFramework.Themes;

namespace SubstrateDemo;

public partial class App : Application
{
    private ServiceProvider? _provider;
    private IServiceScope? _scope;

    protected override async void OnStartup(StartupEventArgs e)
    {
        base.OnStartup(e);
        try
        {
            ThemeManager.Initialize(Theme.Dark);
            var services = new ServiceCollection();
            services.AddSubstrate();
            services.AddSingleton<MainViewModel>();
            services.AddSingleton<MainWindow>();
            _provider = services.BuildServiceProvider();
            _scope = _provider.CreateScope();
            MainWindow = _scope.ServiceProvider.GetRequiredService<MainWindow>();
            MainWindow.Show();
            await _scope.ServiceProvider.GetRequiredService<MainViewModel>().InitializeAsync();
        }
        catch (Exception ex)
        {
            MessageBox.Show(ex.Message, "Startup failed");
            Shutdown(-1);
        }
    }

    protected override void OnExit(ExitEventArgs e)
    {
        _scope?.Dispose();
        _provider?.Dispose();
        base.OnExit(e);
    }
}
```

## 6. Run and explore

You should see the custom title bar, theme selector and Home view. Select Settings, edit the name, return Home and use Back to revisit the same Settings ViewModel. Change the theme in the title bar and watch dynamic resources update.

If a package cannot be found, check the feed and prerelease filter. If XAML cannot resolve the window, check the presentation package and namespace. If a second window opens, remove `StartupUri`. If a ViewModel name appears instead of a view, check its implicit DataTemplate. If the palette is missing, initialise the theme before showing the window.

Next: [navigation](navigation.md), [animations](animations.md), [themes](theme.md) and [custom controls](dependency-property.md).
