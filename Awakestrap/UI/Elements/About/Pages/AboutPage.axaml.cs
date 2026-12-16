// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using Avalonia.Controls;
using Avalonia.Input;
using Avalonia.Animation;
using Awakestrap.UI.ViewModels.About;

namespace Awakestrap.UI.Elements.About.Pages
{
    internal sealed partial class AboutPage : UserControl
    {
        public AboutPage()
        {
            DataContext = new AboutViewModel();
            InitializeComponent();
        }
    }
}
