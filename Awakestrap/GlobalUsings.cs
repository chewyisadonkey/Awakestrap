// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

global using System;
global using System.Collections.Generic;
global using System.Diagnostics;
global using System.Globalization;
global using System.IO;
global using System.Text;
global using System.Text.Json;
global using System.Text.Json.Serialization;
global using System.Text.RegularExpressions;
global using System.Linq;
global using System.Net;
global using System.Net.Http;
global using System.Threading;
global using System.Threading.Tasks;

global using Awakestrap.Enums;
global using Awakestrap.Enums.Messagebox;
global using Awakestrap.Enums.BootstrapperDialogs;
global using Awakestrap.Exceptions;
global using Awakestrap.Extensions;
global using Awakestrap.Models;
global using Awakestrap.Models.APIs;
global using Awakestrap.Models.APIs.Config;
global using Awakestrap.Models.APIs.GitHub;
global using Awakestrap.Models.APIs.Roblox;
global using Awakestrap.Models.APIs.RoValra;
global using Awakestrap.Models.APIs.WebView2;
global using Awakestrap.Models.Attributes;
global using Awakestrap.Models.BloxstrapRPC;
global using Awakestrap.Models.Entities;
global using Awakestrap.Models.AwakestrapStudioRPC;
global using Awakestrap.Models.Manifest;
global using Awakestrap.Models.Persistable;
global using Awakestrap.Models.SettingTasks;
global using Awakestrap.Models.SettingTasks.Base;
global using Awakestrap.Localisation;
global using Awakestrap.UI;
global using Awakestrap.BackgroundUpdater;
global using Awakestrap.Utility;
