# Kitten quick start

Build a Contacts window that updates a full name as you type and greets you when you click Save.

!!! info "Kitten.V {{ kitten }} · {{ status }}"
    Kitten.V restores Substrate.Core {{ substrate }} automatically. No PresentationFramework reference is required.

See [what changed in Preview.3](kitten-preview-3.md) and [how custom templates resolve their context](template-contexts.md).

## 1. Create a WPF application

Use Windows, C# and a WPF-enabled .NET 10 SDK. The tested SDK is 10.0.401. Use a Roslyn host compatible with Microsoft.CodeAnalysis.CSharp 5.9.0.

```powershell
dotnet new wpf -n Contacts -f net10.0
Set-Location Contacts
```

Keep the template's `net10.0-windows` target and `UseWPF` enabled.

## 2. Install one package

In Visual Studio, open Manage NuGet Packages, select nuget.org and enable **Include prerelease**. Choose [Kitten.V {{ kitten }}](https://www.nuget.org/packages/Kitten.V/{{ kitten }}). Alternatively, run this command in the project directory.

```powershell
dotnet add package Kitten.V --version "[{{ kitten }}]"
```

## 3. Bind the Window to itself

Replace `MainWindow.xaml`. RelativeSource Self tells WPF to look for ViewModel on this Window. Its children inherit that DataContext.

```xml
<Window x:Class="Contacts.MainWindow"
        xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml"
        Title="Contacts" Width="360" SizeToContent="Height"
        DataContext="{Binding ViewModel,
                              RelativeSource={RelativeSource Self}}">
    <StackPanel Margin="24">
        <TextBlock Text="First name" />
        <TextBox Text="{Binding FirstName,
                                UpdateSourceTrigger=PropertyChanged}" />
        <TextBlock Text="Last name" />
        <TextBox Text="{Binding LastName,
                                UpdateSourceTrigger=PropertyChanged}" />
        <TextBlock Text="{Binding FullName, Mode=OneWay}" />
    </StackPanel>
</Window>
```

## 4. Generate observable properties

Save the XAML Page. Check C# completion for `ViewModel` and its nested type `ViewModelType`. TextBox.Text supplies string type evidence for FirstName and LastName. PropertyChanged updates the source on each edit. The display binding alone cannot decide how to form FullName.

## 5. Take ownership

Inside `MainWindow` in `MainWindow.xaml.cs`, after the constructor, add a nested class. Leave the existing constructor and InitializeComponent call intact.

```csharp
public partial class ViewModelType : Substrate.Core.SubstrateObject
{
    public string FullName => "Contact";
}
```

Kitten withdraws its generated FullName when it sees yours. Edit the partial class in your project and leave generated files alone.

## 6. Compute the caption

Replace the constant getter with this one.

```csharp
public string FullName => $"{FirstName} {LastName}";
```

Kitten generates a FullNameProperty registration with FirstName and LastName as direct sources. Core notifies the binding when either changes. The getter stays in your code.

## 7. Implement a command

Add this button after the FullName text block inside the panel.

```xml
<Button Content="Save"
        Command="{Binding SaveCommand}"
        CommandParameter="{Binding FullName}" />
```

Add `using System.Threading.Tasks;` and `using System.Windows;` if missing. Put the handler inside ViewModelType, beside the getter.

```csharp
private async Task OnSave(string? fullname)
{
    await Task.Delay(1000);
    MessageBox.Show($"Hello {fullname}");
}
```

The Task return type and string parameter give Kitten the signature for a typed asynchronous SaveCommand. This sample simulates work without persisting data.

## 8. Run and check

```powershell
dotnet run
```

Type Ada and Lovelace. Look for **Ada Lovelace** before moving focus. Select Save and check for **Hello Ada Lovelace** after the delay.

Continue with [collections and templates](examples.md) or [diagnose missing members](troubleshooting.md).
