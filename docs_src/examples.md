# Tutorials and examples

## Show a list of customers

Extend the [Kitten quick start](kitten.md) with a ListBox inside the panel.

```xml
<ListBox ItemsSource="{Binding Customers}"
         SelectedItem="{Binding SelectedCustomer}">
    <ListBox.ItemTemplate>
        <DataTemplate>
            <TextBlock Text="{Binding FirstName}" />
        </DataTemplate>
    </ListBox.ItemTemplate>
</ListBox>
```

Customers supplies the observable collection and the item type used for selection. FirstName inside the DataTemplate belongs to the row. Populate the collection in your application. Supply your own observable collection of partial models to choose the item type.

## Supply your own ViewModel

As an alternative to the nested ViewModelType, declare this property in MainWindow.

```csharp
public Person ViewModel { get; } = new();
```

Move the getter and handler into a top-level `public partial class Person : Substrate.Core.SubstrateObject` and remove the nested class. Keep the Window binding. Kitten follows the declared type. For a binding to `Address.City`, supply an initialised public Address property with a partial address type. Your owned members need their own notification logic.

## Bind a control template

For a partial ContentControl subclass, set the ControlTemplate TargetType to that class. Inside the template, `<TextBlock Text="{TemplateBinding Title}" />` gives Kitten string evidence for a Title dependency property. Existing WPF identifiers are reused. See [limits](limitations.md).

## Register a computed property without Kitten

With Substrate.Core {{ substrate }} ({{ status }}), give Core the names that should trigger a notification. Use the field naming convention shown here.

```csharp
using Substrate.Core;

public class Contact : SubstrateObject
{
    public string? Name { get => Get<string?>(); set => Set(value); }

    public static readonly ComputedProperty LabelProperty =
        ObservableProperty.RegisterComputed<Contact>([nameof(Name)]);

    public string Label => $"Contact: {Name}";
}
```

Set Name and observe PropertyChanged for Name followed by Label. The getter runs when read. For a complete window, follow [Substrate getting started](getting-started.md).
