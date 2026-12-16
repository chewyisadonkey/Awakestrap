// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using Awakestrap.Clients.Contracts;
using Awakestrap.Clients.Model;

namespace Awakestrap.AppData;

internal sealed class RobloxStudioData(IClientLayout layout) : CommonAppData, IAppData
{
    public string ProductName => "Roblox Studio";

    public override string BinaryType => layout.BinaryType!;

    public override string ExecutableName => layout.ExecutableName!;

    public bool IsBundle => layout.Shape == ExecutableShape.MacBundle;

    public override JsonManager<DistributionState> DistributionStateManager => App.StudioState;
}
