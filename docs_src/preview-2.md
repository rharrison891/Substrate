# Solid foundations for WPF development

![Substrate layered S](images/SubstrateNew.png){ width="180" }

**Build more. Configure less.**

Substrate is an MIT-licensed, modular framework for Windows desktop applications built with native WPF and .NET 10. Start with familiar XAML and C#, then add themed controls, observable state, commands, navigation and developer tooling as your application grows.

!!! info "Public release · 0.1.0-preview.2"
    All four packages are available on NuGet. This is a prerelease: APIs and visual styles may change before a stable release.

[Get started](getting-started.md){ .md-button .md-button--primary }
[View on NuGet](https://www.nuget.org/packages/Substrate.PresentationFramework/0.1.0-preview.2){ .md-button }

## Native WPF. Less infrastructure.

- **Build your interface:** [native controls and windows](controls.md), modern editors, [themes](theme.md) and [icons](icons.md).
- **Build your logic:** [observable properties](notify.md), [commands](commands.md) and concise [dependency property registration](dependency-property.md).
- **Build your application:** [navigation](navigation.md), [dependency injection](dependency-injection.md) and [animations](animations.md).
- **Inspect your application:** [overlays and developer tools](developer-tools.md).

Use ordinary WPF bindings, styles and data templates. No consumer source generator or manual import of framework control dictionaries is required.

## Install in your WPF project

For this archived version, enable **Include prerelease** in Visual Studio and select 0.1.0-preview.2.

```powershell
dotnet add package Substrate.PresentationFramework --version 0.1.0-preview.2
```

Explore the [current packages](features.md) and the [roadmap](roadmap.md).
