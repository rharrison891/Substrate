# Framework overview

| Package | Target | Responsibility |
| --- | --- | --- |
| `Substrate.Core` | net10.0 | Observable objects, navigation service and ViewModel lifecycle |
| `Substrate.PresentationFramework` | net10.0-windows | Native WPF controls, properties, window chrome, themes, icons, animations and navigation host |
| `Substrate.DependencyInjection` | net10.0 | Optional Microsoft DI integration |

PresentationFramework and DependencyInjection both depend on Core; neither requires the other. The DI package currently references Microsoft.Extensions.DependencyInjection 11.0.0.

## Development architecture

Roslyn-based development tools discover native WPF types and generate partial control subclasses, property extensions and default styles. Handwritten extensions coexist with generated files. The tools are not runtime dependencies and applications do not need a source generator.

## Current milestone

The initial alpha has been packaged locally and exercised in a fresh WPF application, Substrate Studio. Window chrome, theme initialisation, DI and ViewModel navigation have been demonstrated outside the framework solution. Development-session results included 43 animation checks and 66 navigation checks (109 total); these are reported results, not a new test run for this documentation. Visual polish and broader integration coverage remain ongoing.

See [controls](controls.md), [navigation](navigation.md) and the [roadmap](roadmap.md).
