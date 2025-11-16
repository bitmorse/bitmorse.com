Title: TabBar background color not set
Date: 2021-12-19 14:32
Category: Blog
Tags: ios, swift, development
Slug: tabbar-background-color-not-set
Author: Sam Sulaimanov
Summary: Since iOS 15, all nav bars are transparent by default. Quick fix to restore the old behavior.

Since iOS 15, all nav bars are transparent by default. To restore old behaviour, set scrollEdgeAppearance to the default:

```swift
let appearance = UITabBarAppearance()
UITabBar.appearance().scrollEdgeAppearance = appearance
```

[Source](https://developer.apple.com/forums/thread/682420)
