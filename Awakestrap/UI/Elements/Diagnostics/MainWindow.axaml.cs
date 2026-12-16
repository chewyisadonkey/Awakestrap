// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using Avalonia.Input;
using Awakestrap.UI.Utility;
using Awakestrap.UI.ViewModels.Diagnostics;

namespace Awakestrap.UI.Elements.Diagnostics
{
    internal sealed partial class MainWindow : Base.AvaloniaWindow
    {
        private readonly MainWindowViewModel _viewModel;
        protected override bool ApplyTopPadding => false;

        public MainWindow()
        {
            _viewModel = new MainWindowViewModel();
            DataContext = _viewModel;
            Closed += (_, _) => App.DiagnosticsOpen = false;

            InitializeComponent();
        }

        private void TitleBarGrid_PointerPressed(object? sender, PointerPressedEventArgs e) =>
            TitleBarDrag.HandlePointerPressed(this, e);
    }
}
