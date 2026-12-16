// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using NLog;
using Avalonia;
using Awakestrap;
using Awakestrap.Backend;
using Awakestrap.Startup;
using Awakestrap.Cli;

namespace Awakestrap;

sealed class Program
{
    private static readonly AwakestrapLogger Logger = AwakestrapLogger.For(typeof(Program).FullName!);

    internal static readonly Stopwatch StartupTimer = Stopwatch.StartNew();

    [STAThread]
    public static int Main(string[] args)
    {
        AppInitializer.InitializeNativeResolvers();
        VelopackSetup.Run();

        var cli = CliInvocation.Parse(args);

        if (cli.ShowConsole)
            WindowsConsole.Allocate();

        Logging.Configure(Paths.Logs);
#if DEBUG
        Logger.Warn("Debug build! Expect shit performance due to use of debuggers.");
#endif
        _ = Task.Run(() => AppInitializer.RunMacSecurityDiagnostics());
        NativeLog.Register();

        if (!cli.TryCreateLaunchSettings(out var launchSettings, out int exitCode))
        {
            LogManager.Shutdown();
            return exitCode;
        }

        App.LaunchSettings = launchSettings;

        Logger.Debug($"Log file: {Logging.FileLocation}");

        try
        {
            NativeNotify.Init(ProjectInfo.BundleId);
            BuildAvaloniaApp().StartWithClassicDesktopLifetime(args);
        }
        catch (Exception ex)
        {
            Logger.Fatal(ex, "Unhandled exception during startup");
            throw;
        }
        finally
        {
            LogManager.Shutdown();
        }

        return 0;
    }

    public static AppBuilder BuildAvaloniaApp()
        => AppBuilder.Configure<App>()
            .UsePlatform()
            .UseInterFont()
#if DEBUG
            .WithDeveloperTools()
#endif
            .LogToNLog(Avalonia.Logging.LogEventLevel.Warning)
            .ConfigurePlatformRendering();
}
