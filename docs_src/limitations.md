# Known limitations

## Kitten Preview

- The supported consumer is a Windows C# WPF application targeting `net10.0-windows`. A compatible Roslyn host is required.
- Ambiguous targets, converters, dynamic contexts and runtime resources can hide model types. Declare those members explicitly. ElementName and RelativeSource require a resolvable scope or owner.
- Use direct reads in a public instance getter on a non-generic partial SubstrateObject subclass. Make containing classes partial. Helper methods, nested paths, individual item properties and other instances are outside automatic computed tracking. Manage their subscriptions and cleanup yourself.
- Template setters alone do not establish a dependency property. Attached and read-only generation and arbitrary template paths are outside this preview.
- Temporary WPF builds can omit inline external linked Page items. Prefer local WPF Pages. For linked files, define the item once in a separately imported props file.

## Collection tracking, templates and dialogs

[Core collection tracking](notify.md#collection-dependencies) requires a registered dependency and observable membership changes. [Custom template resolution](template-contexts.md) requires evidence of a source type. Small presenters can clip dialog bodies. Multi-monitor and mixed-DPI manual checks remain open.

## Substrate previews

Some generated controls retain native templates. Added appearance properties may have no effect until a template consumes them. Check [control guidance](controls.md) and test accessibility and keyboard interaction in your application. APIs and styles can change.
