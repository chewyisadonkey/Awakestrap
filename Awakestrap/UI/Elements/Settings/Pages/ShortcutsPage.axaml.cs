// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using Avalonia.Controls;

namespace Awakestrap.UI.Elements.Settings.Pages
{
    internal sealed partial class ShortcutsPage : UserControl
    {
        public ShortcutsPage()
        {
            InitializeComponent();
            MainWindow.OnShown(this, () => App.FrostRPC?.SetPage("Shortcut"));
        }
    }
}