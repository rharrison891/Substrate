# Awaitable animations

The animation API lives in `Substrate.PresentationFramework.Animation`. Animate native double-valued dependency properties or use the convenience extensions.

```csharp
using Substrate.PresentationFramework.Animation;

await panel.FadeOutAsync();
await panel.FadeSlideInAsync(SlideDirection.Left, distance: 40);
await Task.WhenAll(panel.RotateByAsync(360), panel.ScaleAsync(1.2));
await panel.ResetScaleAsync();
```

| Group | Methods |
| --- | --- |
| Opacity | FadeAsync, FadeInAsync, FadeOutAsync |
| Translation | TranslateAsync, TranslateXAsync, TranslateYAsync |
| Scale and rotation | ScaleAsync, ResetScaleAsync, RotateAsync, RotateByAsync |
| Layout | WidthAsync, HeightAsync, ResizeAsync, CollapseWidthAsync, CollapseHeightAsync |
| Combinations | SlideInAsync, SlideOutAsync, FadeSlideInAsync, FadeSlideOutAsync, ZoomInAsync, ZoomOutAsync |
| Effects | PulseAsync, ShakeAsync |

```csharp
await panel.AnimateAsync(UIElement.OpacityProperty, 0.5,
    duration: TimeSpan.FromMilliseconds(300), cancellationToken: token);
```

The default duration is 200 ms with quartic ease-out. `AnimationSettings` controls duration, easing, enabled state and respect for system animation preferences. Completed animations remove their clocks and commit the destination using SetCurrentValue. Cancellation retains the effective value; a replacement animation cancels the previous task on the same target/property and starts from the current value unless an explicit starting value is supplied.

Use UI-thread calls for composite helpers. Fade does not change visibility or hit testing. Layout helpers set explicit dimensions, not Auto. Transform helpers can reuse existing transforms; avoid sharing mutable transforms across elements. Do not mix external storyboards with the runner on the same property without coordinating ownership. The current runner supports doubles, not Color or arbitrary property types.
