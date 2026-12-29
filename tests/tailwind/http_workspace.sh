# Extend the pinned HTTP workspace with the three Tailwind packages.
. tests/http/workspace.sh
mkdir tw tw_build tw_http
cp "$root"/tailwind/*.blood tw/
cp "$root"/tailwind_build/*.blood tw_build/
cp "$root"/tailwind_http/*.blood tw_http/
sed '/members:/s/"client"/"client", "tw", "tw_build", "tw_http"/' workspace.blood > workspace.new
mv workspace.new workspace.blood
sed '/deps: \[/a\
        Dep { name: "tw", caps: [] }\
        Dep { name: "tw_build", caps: [.Fs] }\
        Dep { name: "tw_http", caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
' client/package.blood > client/package.new
mv client/package.new client/package.blood
prepare_http
