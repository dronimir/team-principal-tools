using System;
using System.IO;
using System.Linq;

internal static class TestInstaller
{
    public static void Main(string[] args)
    {
        string desktop = args[0];
        string original = Path.Combine(desktop, "Onimir Career Editor.html");
        using (var stream = new FileStream(original, FileMode.CreateNew))
            stream.WriteByte(42);
        string directory = Path.Combine(desktop, "Onimir Career Editor (2).html");
        Directory.CreateDirectory(directory);
        string locked = Path.Combine(desktop, "Onimir Career Editor (3).html");
        string installed;
        using (var stream = new FileStream(locked, FileMode.CreateNew, FileAccess.Write, FileShare.None))
        {
            stream.SetLength(new FileInfo(args[1]).Length);
            installed = CareerInstaller.Install(desktop);
            if (!Directory.Exists(directory) || installed != Path.Combine(desktop, "Onimir Career Editor (4).html"))
                throw new Exception("Folder or locked file collision failed.");
        }
        if (installed == original || File.ReadAllBytes(original).Single() != 42 ||
            installed != CareerInstaller.Install(desktop) ||
            !File.ReadAllBytes(installed).SequenceEqual(File.ReadAllBytes(args[1])))
            throw new Exception("Install, collision or repeat launch failed.");
        try { CareerInstaller.Install(""); throw new Exception("Expected a missing desktop error."); }
        catch (DirectoryNotFoundException) {}
        Console.WriteLine("Desktop install, repeat, collision and missing desktop passed");
    }
}
