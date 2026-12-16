// SPDX-FileCopyrightText: 2026 Froststrap
//
// SPDX-License-Identifier: MPL-2.0

using System.Runtime.CompilerServices;
using NLog;

namespace Awakestrap;

/// <summary>
/// Thin wrapper over an NLog <see cref="Logger"/> that records the callsite from compile-time caller info,
/// so NLog never has to capture a stack trace (slow under NativeAOT) to render <c>${awakestrap-callsite}</c>.
/// </summary>
internal sealed class AwakestrapLogger(Logger logger)
{
    public static AwakestrapLogger For(string name) => new(LogManager.GetLogger(name));

    public void Trace(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Trace, null, message, file, member);

    public void Debug(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Debug, null, message, file, member);

    public void Debug(Exception exception, string? message = null, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Debug, exception, message ?? exception.Message, file, member);

    public void Info(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Info, null, message, file, member);

    public void Info(Exception exception, string? message = null, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Info, exception, message ?? exception.Message, file, member);

    public void Warn(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Warn, null, message, file, member);

    public void Warn(Exception exception, string? message = null, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Warn, exception, message ?? exception.Message, file, member);

    public void Error(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Error, null, message, file, member);

    public void Error(Exception exception, string? message = null, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Error, exception, message ?? exception.Message, file, member);

    public void Fatal(string message, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Fatal, null, message, file, member);

    public void Fatal(Exception exception, string? message = null, [CallerFilePath] string file = "", [CallerMemberName] string member = "")
        => Write(LogLevel.Fatal, exception, message ?? exception.Message, file, member);

    private void Write(LogLevel level, Exception? exception, string message, string file, string member)
    {
        if (!logger.IsEnabled(level))
            return;

        var logEvent = LogEventInfo.Create(level, logger.Name, exception, null, message);
        logEvent.SetCallerInfo(TypeNameFromPath(file), member, file, 0);
        logger.Log(typeof(AwakestrapLogger), logEvent);
    }

    /// "/src/Awakestrap/UI/MainWindow.axaml.cs" -> "MainWindow"
    private static string TypeNameFromPath(string file)
    {
        string name = Path.GetFileName(file);
        int dot = name.IndexOf('.', StringComparison.Ordinal);
        return dot > 0 ? name[..dot] : name;
    }
}
