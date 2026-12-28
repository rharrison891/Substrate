# Kitten.V 0.1.0-preview.3

Preview.3 improves how Kitten identifies the object behind a WPF binding. It still requires exactly Substrate.Core 0.1.0-preview.4. No Substrate package upgrade is required when moving from Kitten.V Preview.2.

```powershell
dotnet add package Kitten.V --version "[0.1.0-preview.3]"
```

## Explicit items and data-driven tabs

In this example, Kitten can generate `Summary` on the surrounding ViewModel when the tab inherits its context.

```xml
<TabControl>
    <TabItem Header="Overview">
        <TextBlock Text="{Binding Summary}" />
    </TabItem>
</TabControl>
```

For a bound `TabControl.ItemsSource`, both `ItemTemplate` and `ContentTemplate` can contribute properties to the collection item model. Use the same `DataType` on both inline templates and supply a partial model class. A standalone `TabItem.ContentTemplate` still uses the [content property rules](template-contexts.md).

## Styles and context

Simple inline styles with direct setters such as Margin can preserve context. A style that sets DataContext, uses triggers or depends on another style can still block inference. Kitten cannot follow a merged dictionary Source across files.

If the element should inherit its parent?s context, set it explicitly.

```xml
<Border Style="{StaticResource CardStyle}" DataContext="{Binding}">
    <TextBlock Text="{Binding Summary}" />
</Border>
```

This local value overrides a DataContext supplied by a style. Leave it out when the style intentionally supplies the model.

## Selection commands

A bound `SelectionChangedCommand` can use the matching `SelectionChangedCommandParameter` on SubstrateListBox. Bind the parameter to `{Binding SelectedItem, RelativeSource={RelativeSource Self}}` or use `{Binding SelectedItem, ElementName=Rows}` for a named selector. When Kitten can identify one collection item type, it can generate a typed command. Existing command properties remain yours.

## Verification

The solution passed all 625 tests in both Debug and Release. A fresh WPF application also passed both configurations with the staged package and Substrate.Core restored from NuGet.org.
