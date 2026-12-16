// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

namespace Awakestrap
{
    internal static class ProjectInfo
    {
        public const string Name = "Awakestrap";

        // Update this if you publish the fork under a different GitHub account/repository.
        public const string Repository = "Awakestrap/Awakestrap";

        // The remote config feed is signed with Froststrap's key, so it intentionally
        // points at the upstream feed. If you host your own feed, replace this URL and
        // ConfigPublicKeyBase64 in RemoteData.cs.
        public const string RemoteDataUrl = "https://raw.githubusercontent.com/Froststrap/config/refs/heads/main/Data.json";

        public const string BundleId = "xyz.awakestrap.desktop";

        public const string RegistryKey = $@"Software\{Name}";
    }
}
