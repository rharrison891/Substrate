# Icons

`IconBlock` displays an icon and `IconButton` provides a clickable glyph. Both accept an `IconDescriptor` containing a code point and font family. The current providers are Segoe MDL2 Assets and embedded Material Symbols Outlined.

```xml
<StackPanel xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
    xmlns:s="https://substrate.dev/wpf"
    xmlns:i="clr-namespace:Substrate.PresentationFramework.Icons;assembly=Substrate.PresentationFramework"
    Orientation="Horizontal">
    <s:IconBlock Icon="{i:Material Icon=Sunny}" FontSize="24" />
    <s:IconButton Icon="{i:Mdl2 Icon=Search}" ToolTip="Search"
                  AutomationProperties.Name="Search" />
</StackPanel>
```

The explicit icon namespace matches the supplied alpha source, which maps the public URI to Controls only. In C# use `IconFonts.Mdl2.Search` or `IconFonts.Material.Sunny` from `Substrate.PresentationFramework.Icons`. No manual font dictionary imports are required. IconButton's current template displays the glyph rather than arbitrary content; provide an accessible name and tooltip for icon-only actions.

Semantic icon resources, independently selectable icon sets, vectors and sprite atlases are future work.
