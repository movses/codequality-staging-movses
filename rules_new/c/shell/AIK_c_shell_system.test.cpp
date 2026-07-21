#include <cstdlib>
#include <string>

using namespace std;

static inline bool MungeAndDiffTestStderr(const string& golden_filename) {
    string munged_golden = golden_filename + ".munged";
    string munged_captured = string("captured") + ".munged";
    string diffcmd("diff -u " + munged_golden + " " + munged_captured);
    // ruleid: AIK_c_shell_system
    if (system(diffcmd.c_str()) != 0) {
        return false;
    }
    return true;
}

void system_string_param_bad(const string& cmd) {
    // ruleid: AIK_c_shell_system
    system(cmd.c_str());
}

void system_concat_param_bad(const string& path) {
    // ruleid: AIK_c_shell_system
    system(("ls " + path).c_str());
}

void prop_solve_ok() {
    string qbf_tmp_file = "quantor.qdimacs";
    string result_tmp_file = "quantor.out";
    // ok: AIK_c_shell_system
    int res = system(("quantor " + qbf_tmp_file + " -o " + result_tmp_file).c_str());
    (void)res;
}

void system_ok_literal_cpp() {
    // ok: AIK_c_shell_system
    system("ls -la");
}
