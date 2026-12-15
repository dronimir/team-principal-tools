using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Windows.Forms;

[assembly: AssemblyTitle("Onimir Career Editor")]
[assembly: AssemblyCompany("Onimir")]
[assembly: AssemblyProduct("Team Principal Career Editor")]

internal static class CareerInstaller
{
    internal static string Install(string desktop)
    {
        if (String.IsNullOrEmpty(desktop) || !Directory.Exists(desktop))
            throw new DirectoryNotFoundException();

        byte[] editor;
        using (var stream = Assembly.GetExecutingAssembly().GetManifestResourceStream("CareerEditor.html"))
        using (var buffer = new MemoryStream())
        {
            stream.CopyTo(buffer);
            editor = buffer.ToArray();
        }
        // Never overwrite or launch an unrelated file with the same name.
        for (int n = 1; n <= 100; n++)
        {
            string suffix = n == 1 ? "" : " (" + n + ")";
            string path = Path.Combine(desktop, "Onimir Career Editor" + suffix + ".html");
            if (Directory.Exists(path)) continue;
            if (File.Exists(path))
            {
                try
                {
                    var info = new FileInfo(path);
                    if ((info.Attributes & FileAttributes.ReparsePoint) == 0 &&
                        info.Length == editor.Length && File.ReadAllBytes(path).SequenceEqual(editor))
                        return path;
                }
                catch (IOException) { continue; }
                catch (UnauthorizedAccessException) { continue; }
                continue;
            }
            using (var file = new FileStream(path, FileMode.CreateNew, FileAccess.Write))
                file.Write(editor, 0, editor.Length);
            return path;
        }
        throw new IOException();
    }

    [STAThread]
    private static void Main()
    {
        string path = null;
        try
        {
            path = Install(Environment.GetFolderPath(Environment.SpecialFolder.DesktopDirectory));
            Process.Start(new ProcessStartInfo(path) { UseShellExecute = true });
        }
        catch (Exception)
        {
            MessageBox.Show(path == null
                ? "Could not install on your desktop. Choose Open in browser on the download page."
                : "Saved on your desktop. Open " + Path.GetFileName(path) + " in your browser.",
                "Onimir Career Editor", MessageBoxButtons.OK, MessageBoxIcon.Information);
        }
    }
}
