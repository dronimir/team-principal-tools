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
        string installed = CareerInstaller.Install(desktop);
        if (installed == original || File.ReadAllBytes(original).Single() != 42 ||
            installed != CareerInstaller.Install(desktop) ||
            !File.ReadAllBytes(installed).SequenceEqual(File.ReadAllBytes(args[1])))
            throw new Exception("Install, collision or repeat launch failed.");
        try { CareerInstaller.Install(""); throw new Exception("Expected a missing desktop error."); }
        catch (DirectoryNotFoundException) {}
        Console.WriteLine("Desktop install, repeat, collision and missing desktop passed");
    }
}
