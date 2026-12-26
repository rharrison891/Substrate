# Framework overview

Substrate {{ current }} is distributed in five NuGet packages. Install only the parts your application needs. In Visual Studio, select nuget.org and enable **Include prerelease**.

| Package | Responsibility |
| --- | --- |
| [Substrate.Core](https://www.nuget.org/packages/Substrate.Core/{{ current }}) | Observable objects, commands, navigation and ViewModel lifecycle |
| [Substrate.PresentationFramework](https://www.nuget.org/packages/Substrate.PresentationFramework/{{ current }}) | Native WPF controls, property helpers, themes, icons, window chrome, overlays and animation |
| [Substrate.DependencyInjection](https://www.nuget.org/packages/Substrate.DependencyInjection/{{ current }}) | Optional Microsoft DI integration |
| [Substrate.DeveloperTools](https://www.nuget.org/packages/Substrate.DeveloperTools/{{ current }}) | Extensible in-application developer console |
| [Substrate.Logging](https://www.nuget.org/packages/Substrate.Logging/{{ current }}) | In-memory logging provider for [console log inspection](developer-tools.md#inspect-logs-and-bindings) |

Logging targets .NET Standard 2.0. Core and DI target .NET 10. WPF applications target `net10.0-windows` with `UseWPF` enabled. PresentationFramework and DeveloperTools are Windows-specific.

## Native by design

The framework's external Roslyn development tools generate partial subclasses of native WPF controls and default styles. Consumers use compiled packages, not the generator. WPF retains ownership of dependency property values, bindings, templates and event dispatch. Native controls can be mixed with Substrate controls.

## Release and licensing

{{ current }} is a prerelease distributed under MIT. Embedded Material Symbols fonts are distributed under Apache 2.0, with notices included in the presentation package. The preview is not a promise of stable APIs or exhaustive visual and accessibility coverage.

[Install the framework](getting-started.md) or explore [developer tools](developer-tools.md).
