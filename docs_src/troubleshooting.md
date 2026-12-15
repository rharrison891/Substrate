# Troubleshooting

## Package restore fails

Check [release status](releases.md), NuGet.org and the prerelease filter. Restore and rebuild after package changes. For Kitten verify that `obj/project.assets.json` resolves Substrate.Core {{ substrate }}.

## A property is missing

Save the XAML and confirm the build action is Page. Check the self binding, namespace and partial class placement against the [quick start](kitten.md). Removing the last binding can remove a generated property. Remove stale references or declare it yourself.

## Start with the first diagnostic

| Diagnostic | Check |
| --- | --- |
| KTV3008 | A declared member conflicts with generation |
| KTV3016 | Command parameter and handler signature agree |
| KTV3024 | Observable coverage for getter inputs |
| KTV3025 | Circular dependencies between computed getters |
| KTV3026 | Matching Core computed API |

Designer warnings can be stale. Check the C# build and reopen the designer. For IDE-only analyzer failures record the host version and diagnostic before restarting.

## Window or theme problems

Remove StartupUri when DI creates the window. Initialise the theme before showing it. If navigation displays a type name, check the implicit DataTemplate. Compare [the working setup](getting-started.md).


For feedback, bug reports and licensing enquiries, email [substratewpf@gmail.com](mailto:substratewpf@gmail.com). Follow [@SubstrateWPF on X](https://x.com/SubstrateWPF) or visit [Substrate Solutions](https://substratesolutions.co.uk/).
