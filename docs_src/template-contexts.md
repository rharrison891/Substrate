# Custom templates and generation pipeline

Technical specification for **Kitten.V 0.1.0-preview.2**. Start with a WPF window whose DataContext is a partial `ShellModel : SubstrateObject`. Its handwritten `public DetailModel Detail { get; } = new();` supplies another partial SubstrateObject. The fragments use `s` for `https://substrate.dev/wpf` and `local` for the application's CLR namespace.

## Before and after

Preview.1 could parse each binding below yet omit members inside these custom slots. The same markup can now establish ownership. For each example the content supplies the runtime value and the paired inline template describes its presentation.

### Window title bar

```xml
<s:SubstrateWindow LeftTitleBarContent="{Binding}" RightTitleBarContent="{Binding Detail}">
    <s:SubstrateWindow.LeftTitleBarContentTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding Caption}" />
        </DataTemplate>
    </s:SubstrateWindow.LeftTitleBarContentTemplate>
    <s:SubstrateWindow.RightTitleBarContentTemplate>
        <DataTemplate>
            <Button Content="Save" Command="{Binding SaveCommand}" />
        </DataTemplate>
    </s:SubstrateWindow.RightTitleBarContentTemplate>
</s:SubstrateWindow>
```

Previously both slots could be skipped. Now the left caption belongs to `ShellModel` and the right command belongs to `DetailModel`. Implement `partial void OnSave()` on the detail class.

### Conditional content

```xml
<s:SubstrateConditionalControl Predicate="{Binding Active}"
                               TrueContent="{Binding}"
                               FalseContent="{Binding Detail}">
    <s:SubstrateConditionalControl.TrueContentTemplate>
        <DataTemplate>
            <Button Command="{Binding AcceptCommand}" />
        </DataTemplate>
    </s:SubstrateConditionalControl.TrueContentTemplate>
    <s:SubstrateConditionalControl.FalseContentTemplate>
        <DataTemplate DataType="{x:Type local:DetailModel}">
            <TextBlock Text="{Binding Reason}" />
        </DataTemplate>
    </s:SubstrateConditionalControl.FalseContentTemplate>
</s:SubstrateConditionalControl>
```

Previously even a typed template could lack a generation owner. Now `AcceptCommand` belongs to the current shell and `Reason` to its detail. `NullContent="{Binding .}"` with `NullContentTemplate` can similarly present the shell for an unknown predicate.

### Third-party controls

Assume `local:Card` inherits a WPF dependency property `FrontContent` and a writable `DataTemplate` property `FrontContentTemplate`. Its presenter must actually display that content.

```xml
<local:Card FrontContent="{Binding Detail}">
    <local:Card.FrontContentTemplate>
        <DataTemplate>
            <StackPanel>
                <TextBlock Text="{Binding Reason}" />
                <Button Content="Save" Command="{Binding SaveCommand}" />
            </StackPanel>
        </DataTemplate>
    </local:Card.FrontContentTemplate>
</local:Card>
```

Previously the custom name could prevent planning. Now both members resolve to the detail. This rule uses WPF and CLR contracts independently of any Substrate control list. A handwritten property or command remains yours.

## From XAML to C#

Follow the conditional example through the incremental generator.

| Stage | Input and resulting evidence |
| --- | --- |
| XAML ingestion and parsing | A WPF Page becomes declarations, property elements and binding sites. The snapshot retains `FalseContent="{Binding Detail}"` as well as the template body and any competing assignments. |
| Context discovery | The inline DataTemplate starts a new scope. Removing the `Template` suffix identifies `FalseContent` as a candidate input. `ItemTemplate` retains its collection semantics. |
| Semantic resolution | CLR symbols verify the host, readable and writable instance property, DataTemplate property and WPF dependency property identifier for bound content. The handwritten `Detail` type agrees with the CLR type hint. |
| Binding and generation planning | Compose the path through `Detail` and resolve `Reason` against the TextBlock text target. Plan a string property there. The true branch passes through the shell and the Button command target calls for a command. |
| Projection and ownership | Preserve `ShellModel.Detail`. Project only missing members onto eligible partial types and validate them in a private compilation before emission. |
| Generated C# | The shell exposes a lazily created command with an implementation hook. The detail exposes an observable string. Excerpts follow. |

```csharp
partial class ShellModel
{
    private global::Substrate.Core.SubstrateCommand? __kittenCommand_AcceptCommand;
    public global::Substrate.Core.SubstrateCommand AcceptCommand =>
        __kittenCommand_AcceptCommand ??= new global::Substrate.Core.SubstrateCommand(() => OnAccept());
    partial void OnAccept();
}

partial class DetailModel
{
    public global::System.String Reason
    {
        get => base.Get<global::System.String>();
        set => base.Set(value);
    }
}
```

## Diagnostics and limits

A compatible `DataType="{x:Type local:DetailModel}"` can refine an object slot, type a missing bound property or identify a separate owner without a local value. It cannot create the runtime object. Literal `DataType="local:DetailModel"` is a string key. Simple paths, property-element bindings and explicit object elements can also establish input.

When required evidence is missing, check KTV3010 and supply a resolvable source. For KTV3004 compare the declared property type with the type hint. Duplicate assignments, hidden or unpaired properties, explicit null and value-changing converters do not justify generating on the outer model. Shared resources, arbitrary naming schemes and runtime selectors remain outside this convention. Declare members explicitly where the input is known only at runtime.
