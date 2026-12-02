# Framework overview

| Package | What it provides |
| --- | --- |
| `Substrate.PresentationFramework` | WPF controls, window chrome, default styles, theme resources, and icons. |
| `Substrate.Core` | Presentation-independent building blocks for observable view models and navigation. |
| `Substrate.DependencyInjection` | Service registration for apps that use dependency injection. |

Use [theme resources](theme.md) when styling a view and [named icons](icons.md) for actions. When extending the framework, the [dependency property](dependency-property.md) helpers and [observable view model](notify.md) base type cover common WPF and MVVM tasks.

Substrate's development tooling generates reusable framework code. Applications consume the compiled packages and can use the resulting controls directly in XAML.
