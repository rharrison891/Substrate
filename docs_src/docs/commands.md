# Commands

Substrate.Core provides synchronous and asynchronous commands for standard WPF command bindings.

```csharp
using Substrate.Core;

public sealed class SearchViewModel : SubstrateObject
{
    public SearchViewModel(Func<string, CancellationToken, Task> search)
    {
        SearchCommand = new AsyncSubstrateCommand(
            (_, token) => search(Query, token),
            _ => !string.IsNullOrWhiteSpace(Query));
    }

    public AsyncSubstrateCommand SearchCommand { get; }

    public string Query
    {
        get => Get<string?>() ?? "";
        set
        {
            if (Set<string?>(value))
                SearchCommand.RaiseCanExecuteChanged();
        }
    }
}
```

Set the window’s `DataContext` to an instance of this view model and use the XAML example in [controls](controls.md).

`SubstrateCommand<T>` and `AsyncSubstrateCommand<T>` accept compatible
parameters and expose `RaiseCanExecuteChanged()`. Await `ExecuteAsync` from
code, and pass the token into cancellable operations. The async command
exposes `IsExecuting`, `CanCancel` and `Cancel()`. A caller awaiting
`ExecuteAsync` observes faults. The WPF `ICommand.Execute` path reports
faults through `ExecutionFailed` when it has a subscriber and otherwise
propagates them through the async context.

While an async command is running, another call returns without starting or
queuing work. Cancellation requests the supplied token. The operation must
observe it. A matching cancellation ends normally. Use UI commands on the UI
thread, as notifications run on the calling or captured context. Untyped and
nullable parameters accept null. A non-nullable value type rejects null.

Use native `Button.Command` for normal button actions. Generated event
commands such as `TextChangedCommand` or `SelectionChangedCommand` also
support native CLR event subscribers. By default the command parameter is the
native event args. A configured command parameter supplies its current value,
including explicit `null`.
