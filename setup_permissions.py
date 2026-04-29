import json, os

p = os.path.expanduser(r'~\.claude\settings.json')
with open(p, encoding='utf-8') as f:
    d = json.load(f)

d.setdefault('permissions', {}).setdefault('Bash', {}).setdefault('allow', [])

cmds = [
    # ==================== SHELL ESSENTIALS ====================
    'cd *', 'pwd', 'pushd *', 'popd *', 'dirs *',
    'export *', 'set *', 'unset *', 'env *', 'printenv *', 'envsubst *',
    'source *', '. *', 'alias *', 'unalias *',
    'echo *', 'printf *', 'read *', 'readonly *', 'declare *', 'typeset *', 'local *',
    'test *', '[ *', '[[ *', 'true', 'false', 'yes *',
    'shift *', 'getopts *', 'getopt *',
    'trap *', 'ulimit *', 'umask *',
    'complete *', 'compgen *', 'bind *', 'bindkey *',
    'history *', 'fc *',
    'enable *', 'disable *', 'builtin *', 'command *', 'hash *', 'type *',
    'exit *', 'return *', 'exec *', 'eval *',
    'bg *', 'fg *', 'jobs *', 'disown *', 'suspend *', 'logout *',
    'sleep *', 'wait *', 'time *', 'timeout *', 'flock *',
    'date *', 'cal *', 'ntpdate *', 'hwclock *', 'timedatectl *',

    # ==================== FILESYSTEM ====================
    'ls *', 'dir *', 'vdir *', 'tree *',
    'find *', 'locate *', 'updatedb *', 'fd *', 'fdfind *',
    'which *', 'where *', 'whereis *', 'whatis *', 'apropos *', 'type *',
    'mkdir *', 'rmdir *', 'install *',
    'touch *', 'stat *', 'file *', 'realpath *', 'readlink *', 'dirname *', 'basename *',
    'cat *', 'tac *', 'nl *', 'head *', 'tail *', 'more *', 'less *', 'most *',
    'cp *', 'mv *', 'rm *', 'del *', 'copy *', 'move *', 'ren *', 'rename *', 'rename-item *',
    'ln *', 'mklink *', 'readlink *',
    'xcopy *', 'robocopy *', 'rsync *',
    'chmod *', 'chown *', 'chgrp *', 'chattr *', 'lsattr *',
    'icacls *', 'attrib *', 'takeown *', 'cacls *',
    'dd *', 'df *', 'du *', 'ncdu *', 'dust *',
    'mount *', 'umount *', 'mountvol *', 'findmnt *', 'losetup *',
    'sync *', 'fsync *', 'fstrim *',
    'mktemp *', 'tempfile *',
    'seq *', 'shuf *', 'shred *', 'truncate *',

    # ==================== TEXT PROCESSING ====================
    'grep *', 'egrep *', 'fgrep *', 'rg *', 'ag *', 'ack *', 'pt *',
    'awk *', 'gawk *', 'mawk *', 'nawk *',
    'sed *', 'gsed *',
    'cut *', 'tr *', 'paste *', 'join *', 'split *', 'csplit *',
    'sort *', 'uniq *', 'comm *', 'cmp *', 'diff *', 'sdiff *', 'diff3 *',
    'patch *', 'interdiff *', 'combinediff *', 'filterdiff *',
    'wc *', 'nl *', 'fmt *', 'fold *', 'pr *',
    'expand *', 'unexpand *', 'iconv *', 'recode *',
    'tee *', 'xargs *', 'column *', 'colrm *',
    'strings *', 'od *', 'hexdump *', 'xxd *', 'base64 *', 'base32 *', 'basenc *',
    'rev *', 'tac *',
    'md5sum *', 'sha1sum *', 'sha256sum *', 'sha512sum *',
    'cksum *', 'sum *', 'b2sum *', 'shasum *',
    'aspell *', 'hunspell *', 'ispell *',

    # ==================== ARCHIVING / COMPRESSION ====================
    'tar *', 'star *', 'gtar *',
    'gzip *', 'gunzip *', 'zcat *', 'gzcat *',
    'bzip2 *', 'bunzip2 *', 'bzcat *',
    'zip *', 'unzip *', 'zipcloak *', 'zipnote *', 'zipsplit *',
    '7z *', '7za *', '7zr *',
    'rar *', 'unrar *', 'rar2fs *',
    'xz *', 'unxz *', 'xzcat *',
    'lz4 *', 'unlz4 *', 'lz4cat *',
    'zstd *', 'unzstd *', 'zstdcat *',
    'compress *', 'uncompress *', 'zcat *',
    'lzma *', 'unlzma *', 'lzcat *',
    'lzop *', 'unlzop *',
    'ar *', 'cpio *', 'afio *',
    'cabextract *', 'unshield *',
    'isoinfo *', 'genisoimage *', 'mkisofs *', 'xorriso *',
    'rpm2cpio *', 'rpm2archive *',
    'dpkg-deb *', 'ar *',

    # ==================== NETWORK / INTERNET ====================
    'curl *', 'wget *', 'curl-config *',
    'axel *', 'aria2 *', 'aria2c *',
    'ssh *', 'ssh-add *', 'ssh-agent *', 'ssh-keygen *', 'ssh-keyscan *', 'ssh-copy-id *',
    'scp *', 'sftp *', 'rsync *',
    'telnet *', 'nc *', 'netcat *', 'ncat *', 'socat *', 'nmap *',
    'ping *', 'ping6 *', 'fping *', 'hping *', 'hping3 *',
    'traceroute *', 'tracert *', 'tracepath *', 'mtr *',
    'nslookup *', 'dig *', 'host *', 'hostname *', 'dnsmasq *',
    'ip *', 'ifconfig *', 'ipconfig *', 'iwconfig *', 'ethtool *',
    'netstat *', 'ss *', 'arp *', 'arping *', 'route *', 'routel *',
    'tcpdump *', 'tshark *', 'wireshark *', 'dumpcap *',
    'iptables *', 'ip6tables *', 'nft *', 'ufw *', 'firewall-cmd *', 'netsh *',
    'mail *', 'mailx *', 'sendmail *', 'mutt *', 'neomutt *', 'alpine *',
    'ftp *', 'lftp *', 'tftp *', 'ncftp *', 'yafc *',
    'lynx *', 'links *', 'w3m *', 'elinks *',
    'whois *', 'jwhois *',
    'finger *', 'rwho *', 'rusers *',
    'xdg-open *', 'open *', 'start *',

    # ==================== PROCESS / SYSTEM ====================
    'ps *', 'pstree *', 'pidof *', 'pgrep *', 'pkill *', 'kill *', 'killall *',
    'top *', 'htop *', 'atop *', 'iotop *', 'btop *', 'bpytop *', 'glances *',
    'free *', 'vmstat *', 'iostat *', 'mpstat *', 'sar *', 'sadf *',
    'uptime *', 'w *', 'who *', 'whoami *', 'whoami', 'id *', 'groups *', 'users *',
    'last *', 'lastb *', 'lastlog *',
    'uname *', 'arch *', 'hostname *', 'hostnamectl *', 'domainname *',
    'lscpu *', 'lspci *', 'lsblk *', 'lsusb *', 'lshw *', 'lsscsi *', 'lsdev *',
    'dmidecode *', 'biosdecode *',
    'dmesg *', 'journalctl *', 'logread *',
    'lsmod *', 'modprobe *', 'modinfo *', 'insmod *', 'rmmod *', 'depmod *',
    'systemctl *', 'service *', 'chkconfig *', 'update-rc.d *', 'rc-service *',
    'crontab *', 'at *', 'atq *', 'atrm *', 'batch *',
    'nice *', 'renice *', 'ionice *', 'nohup *', 'chrt *', 'taskset *',
    'screen *', 'tmux *', 'byobu *', 'dtach *', 'abduco *',
    'watch *', 'entr *', 'inotifywait *', 'inotifywatch *', 'fswatch *',
    'strace *', 'ltrace *', 'perf *', 'bpftrace *', 'dtrace *',
    'gdb *', 'lldb *', 'valgrind *', 'heaptrack *', 'massif *', 'callgrind *',
    'script *', 'scriptreplay *',

    # ==================== USERS / PERMISSIONS / AUTH ====================
    'su *', 'sudo *', 'sudoedit *', 'doas *', 'pkexec *', 'run0 *',
    'passwd *', 'chpasswd *', 'smbpasswd *',
    'adduser *', 'useradd *', 'deluser *', 'userdel *',
    'addgroup *', 'groupadd *', 'delgroup *', 'groupdel *',
    'usermod *', 'groupmod *',
    'chage *', 'chfn *', 'chsh *',
    'vipw *', 'vigr *',
    'visudo *',
    'newusers *', 'pwck *', 'grpck *',
    'faillog *', 'pam_tally *',
    'getfacl *', 'setfacl *',

    # ==================== DISK / FILESYSTEM TOOLS ====================
    'fdisk *', 'cfdisk *', 'sfdisk *', 'gdisk *', 'sgdisk *',
    'parted *', 'partprobe *', 'partx *', 'kpartx *',
    'blkid *', 'findfs *', 'wipefs *',
    'mkfs *', 'mkfs.* *', 'fsck *', 'fsck.* *',
    'tune2fs *', 'dumpe2fs *', 'resize2fs *', 'e2fsck *', 'e2label *',
    'badblocks *', 'mke2fs *', 'debugfs *',
    'mkswap *', 'swapon *', 'swapoff *', 'swaplabel *',
    'mdadm *', 'mdmon *',
    'pvcreate *', 'pvremove *', 'pvdisplay *', 'pvs *', 'pvscan *', 'pvck *',
    'vgcreate *', 'vgremove *', 'vgdisplay *', 'vgs *', 'vgscan *', 'vgck *',
    'lvcreate *', 'lvremove *', 'lvdisplay *', 'lvs *', 'lvscan *',
    'cryptsetup *', 'veritysetup *', 'integritysetup *',
    'hdparm *', 'sdparm *', 'smartctl *', 'smartd *',
    'udevadm *', 'systemd-analyze *', 'systemd-delta *',
    'logrotate *', 'logwatch *', 'logcheck *', 'syslog *',
    'mknod *',

    # ==================== BOOT / KERNEL ====================
    'grub-install *', 'grub-mkconfig *', 'grub-mkrescue *', 'update-grub *',
    'efibootmgr *', 'bootctl *',
    'sysctl *', 'systool *',
    'kexec *', 'kdump *', 'makedumpfile *',
    'runlevel *', 'telinit *', 'init *',
    'reboot *', 'halt *', 'poweroff *', 'shutdown *',
    'bcdedit *', 'bootcfg *', 'bootsect *',

    # ==================== TERMINAL / CONSOLE ====================
    'clear *', 'reset *', 'tput *', 'stty *', 'tty *',
    'setterm *', 'chvt *', 'deallocvt *', 'openvt *', 'fgconsole *',
    'showkey *', 'loadkeys *', 'dumpkeys *', 'setfont *',
    'resize *', 'xterm *',

    # ==================== PACKAGE MANAGERS (ALL) ====================
    'pip *', 'pip3 *', 'pip3.* *', 'python *', 'python3 *', 'py *', 'uv *', 'uvx *',
    'conda *', 'mamba *', 'micromamba *', 'miniforge *',
    'npm *', 'npx *', 'yarn *', 'pnpm *', 'bun *', 'bunx *',
    'brew *', 'port *', 'fink *',
    'apt *', 'apt-get *', 'apt-cache *', 'apt-file *', 'aptitude *', 'dpkg *',
    'yum *', 'dnf *', 'rpm *', 'rpmbuild *', 'yumex *',
    'pacman *', 'pamac *', 'yay *', 'paru *', 'trizen *', 'pikaur *',
    'zypper *', 'yast *', 'rpm *',
    'snap *', 'flatpak *', 'appimaged *', 'appimagetool *',
    'apk *', 'emerge *', 'equery *', 'eix *', 'eselect *', 'revdep-rebuild *',
    'xbps *', 'xbps-install *', 'xbps-query *', 'xbps-remove *',
    'nix *', 'nix-env *', 'nix-shell *', 'nix-build *', 'nix-channel *',
    'guix *', 'guix package *', 'guix shell *',
    'choco *', 'scoop *', 'winget *', 'msiexec *',
    'urpmi *', 'urpme *', 'urpmq *',
    'eopkg *', 'solbuild *',
    'paludis *', 'cave *',
    'slackpkg *', 'slapt-get *',
    'pkg *', 'pkg_add *', 'pkg_delete *', 'pkg_info *',
    'swupd *',
    '0install *',

    # ==================== BUILD / COMPILE ====================
    'make *', 'gmake *', 'cmake *', 'cmake-gui *',
    'ninja *', 'meson *', 'scons *', 'bazel *', 'bazelisk *', 'buck2 *', 'pants *',
    'gcc *', 'g++ *', 'clang *', 'clang++ *', 'cc *', 'c99 *',
    'ld *', 'ar *', 'as *', 'ranlib *', 'strip *', 'size *',
    'nm *', 'objdump *', 'readelf *', 'elfedit *', 'ldd *', 'ldconfig *',
    'pkg-config *', 'pkgconf *', 'pkgconfig *',
    'autoconf *', 'autoheader *', 'autom4te *', 'autoreconf *',
    'automake *', 'aclocal *',
    'libtool *', 'libtoolize *', 'glibtoolize *',
    'bison *', 'flex *', 'yacc *', 'lex *',
    'nasm *', 'yasm *', 'fasm *', 'masm *',
    'protoc *', 'grpc_cpp_plugin *', 'buf *',
    'thrift *',
    'capnp *', 'capnpc *',
    'swig *',

    # ==================== VERSION CONTROL ====================
    'git *', 'git-lfs *', 'git-flow *', 'git-secrets *',
    'tig *', 'lazygit *', 'gitui *', 'gitk *', 'gitg *', 'git-cola *', 'git-gui *',
    'gh *', 'glab *', 'hub *', 'gist *',
    'hg *', 'svn *', 'svnadmin *', 'svnlook *', 'svnsync *',
    'fossil *', 'bzr *', 'cvs *', 'p4 *', 'p4d *', 'p4v *',
    'mtn *', 'darcs *', 'tla *', 'arch *',
    'diffstat *', 'gitk *', 'qgit *',

    # ==================== LANGUAGES (ALL MAJOR) ====================

    # Python
    'python *', 'python3 *', 'py *', 'ipython *', 'bpython *', 'ptpython *',
    'black *', 'ruff *', 'flake8 *', 'pylint *', 'mypy *', 'pyright *', 'pytype *', 'pyre *',
    'isort *', 'autoflake *', 'autopep8 *', 'yapf *',
    'pytest *', 'tox *', 'nox *', 'coverage *', 'nose *', 'nosetests *',
    'pipenv *', 'poetry *', 'virtualenv *', 'venv *', 'pyenv *', 'pipx *',
    'twine *', 'build *', 'wheel *', 'setuptools *',
    'jupyter *', 'jupyter-lab *', 'jupyter-nbconvert *',
    'sphinx-build *', 'sphinx-apidoc *', 'sphinx-quickstart *',

    # Node / JS / TS
    'node *', 'nodejs *', 'tsc *', 'ts-node *', 'tsx *', 'tsup *',
    'eslint *', 'prettier *', 'biome *', 'oxlint *', 'deno *',
    'esbuild *', 'rollup *', 'vite *', 'webpack *', 'parcel *', 'swc *', 'turbo *',
    'nx *', 'lerna *', 'lage *', 'lage *',
    'jest *', 'vitest *', 'mocha *', 'ava *', 'cypress *', 'playwright *',
    'next *', 'nuxt *', 'gatsby *', 'remix *', 'svelte-kit *',
    'ng *', 'ionic *', 'expo *', 'react-native *',

    # Go
    'go *', 'gofmt *', 'golint *', 'gopls *', 'goimports *',
    'goreleaser *', 'ko *', 'tinygo *',
    'dlv *',

    # Rust
    'cargo *', 'rustc *', 'rustup *', 'rustfmt *', 'rust-analyzer *',
    'clippy-driver *', 'cargo-clippy *',
    'cargo-audit *', 'cargo-deny *', 'cargo-watch *', 'cargo-edit *',
    'wasm-pack *', 'wasm-bindgen *',
    'trunk *', 'leptosfmt *',

    # Java / JVM
    'java *', 'javac *', 'javadoc *', 'javap *', 'jar *', 'jarsigner *', 'keytool *',
    'mvn *', 'mvnw *', 'mvnw.cmd *', 'gradle *', 'gradlew *', 'gradlew.bat *',
    'sbt *', 'ant *', 'ivy *',
    'kotlin *', 'kotlinc *', 'kotlinc-jvm *',
    'scala *', 'scalac *', 'scalafmt *', 'amm *', 'cs *',
    'clojure *', 'lein *', 'boot *', 'deps *', 'bb *', 'babashka *',
    'groovy *', 'groovyc *', 'groovysh *',

    # .NET
    'dotnet *', 'msbuild *', 'nuget *', 'vstest *', 'nunit *', 'xunit *',
    'csc *', 'csi *', 'fsi *', 'fsc *', 'ilasm *', 'ildasm *',
    'paket *', 'fake *',

    # C / C++
    'gcc *', 'g++ *', 'clang *', 'clang++ *', 'clang-tidy *', 'clang-format *',
    'cmake *', 'qmake *', 'qmake6 *',
    'ccmake *', 'ctest *', 'cpack *',
    'conan *', 'vcpkg *', 'cget *', 'hunter *',
    'cppcheck *', 'cpplint *', 'include-what-you-use *',
    'ccache *', 'distcc *', 'sccache *',

    # Ruby
    'ruby *', 'irb *', 'pry *',
    'gem *', 'bundle *', 'bundler *', 'rake *', 'rails *', 'thor *',
    'rspec *', 'cucumber *', 'minitest *',
    'rubocop *', 'standardrb *', 'reek *',
    'jekyll *', 'middleman *',

    # PHP
    'php *', 'composer *', 'phpunit *', 'phpstan *', 'psalm *', 'phpcs *', 'phpcbf *',
    'artisan *', 'wp *', 'drush *', 'symfony *',
    'pecl *', 'pear *',

    # Perl
    'perl *', 'perldoc *', 'prove *',
    'cpan *', 'cpanm *', 'cpanp *', 'cpan-shell *',
    'perlcritic *', 'perltidy *',

    # Lua
    'lua *', 'luajit *', 'lua5.* *',
    'luarocks *', 'luacheck *', 'stylua *',

    # R
    'R *', 'Rscript *', 'R CMD *', 'R-devel *',
    'radian *',

    # Haskell
    'ghc *', 'ghci *', 'runghc *', 'runhaskell *',
    'cabal *', 'stack *', 'hpack *',
    'hlint *', 'fourmolu *', 'ormolu *', 'stylish-haskell *',

    # OCaml
    'ocaml *', 'ocamlc *', 'ocamlopt *', 'utop *',
    'opam *', 'dune *', 'ocamlfind *',
    'ocamlformat *', 'ocp-indent *',

    # Swift
    'swift *', 'swiftc *', 'xcodebuild *', 'xcode-select *',
    'swiftlint *', 'swiftformat *',
    'xcrun *', 'xctest *',

    # Erlang / Elixir
    'erl *', 'erlc *', 'escript *', 'rebar3 *',
    'elixir *', 'elixirc *', 'iex *', 'mix *', 'hex *',
    'credo *', 'dialyzer *',

    # Zig
    'zig *', 'zig build *', 'zig run *', 'zig test *',

    # D
    'dmd *', 'ldc2 *', 'gdc *', 'dub *', 'dfmt *',

    # Nim
    'nim *', 'nimble *', 'nimpretty *', 'nimsuggest *',

    # Crystal
    'crystal *', 'shards *', 'crystalline *',

    # V
    'v *', 'v run *', 'v build *', 'v test *',

    # Dart / Flutter
    'dart *', 'flutter *', 'pub *', 'dartanalyzer *',
    'dartfmt *', 'dartdoc *',

    # Julia
    'julia *', 'juliaup *',

    # Fortran
    'gfortran *', 'ifort *', 'ifx *', 'flang *', 'fpm *',

    # Assembly
    'nasm *', 'yasm *', 'fasm *', 'masm *', 'tasm *',
    'gas *', 'm4 *',

    # ==================== DATABASES ====================
    'mysql *', 'mysqldump *', 'mysqladmin *', 'mysqlcheck *', 'mysqlshow *',
    'psql *', 'pg_dump *', 'pg_restore *', 'createdb *', 'dropdb *',
    'sqlite3 *', 'sqlite *',
    'redis-cli *', 'redis-server *', 'redis-sentinel *',
    'mongosh *', 'mongo *', 'mongod *', 'mongos *', 'mongodump *', 'mongorestore *',
    'sqlcmd *', 'bcp *', 'osql *',
    'cqlsh *', 'nodetool *',
    'cockroach *', 'cockroachdb *',
    'influx *', 'influxd *',
    'clickhouse-client *', 'clickhouse-server *',
    'sqlmesh *',

    # ==================== DOCKER / K8S / CONTAINERS ====================
    'docker *', 'docker-compose *', 'docker compose *',
    'containerd *', 'ctr *', 'nerdctl *',
    'podman *', 'buildah *', 'skopeo *',
    'kubectl *', 'k9s *', 'kubectx *', 'kubens *',
    'helm *', 'helmfile *', 'kustomize *', 'kpt *',
    'minikube *', 'kind *', 'k3s *', 'k3d *', 'microk8s *',
    'istioctl *', 'linkerd *',
    'argocd *', 'flux *',

    # ==================== CLOUD / INFRA ====================
    'aws *', 'sam *', 'cdk *',
    'gcloud *', 'gsutil *', 'bq *',
    'az *', 'azcopy *', 'azure *',
    'doctl *', 'do *',
    'flyctl *', 'fly *',
    'heroku *', 'hk *',
    'netlify *', 'netlify-cli *',
    'vercel *', 'vc *',
    'wrangler *', 'cloudflared *',
    'terraform *', 'tofu *', 'terragrunt *',
    'pulumi *', 'pulumi-language-* *',
    'ansible *', 'ansible-playbook *', 'ansible-galaxy *', 'ansible-vault *',
    'vagrant *', 'packer *', 'boundary *', 'waypoint *',
    'vault *', 'consul *', 'nomad *',
    'openstack *', 'nova *', 'neutron *', 'glance *',
    'linode-cli *', 'upcloud *', 'scaleway *', 'exo *',

    # ==================== EDITORS / IDE ====================
    'vim *', 'vi *', 'view *', 'rvim *', 'gvim *',
    'nvim *', 'neovide *',
    'nano *', 'pico *', 'joe *', 'jed *', 'mcedit *',
    'emacs *', 'emacsclient *', 'spacemacs *', 'doom *',
    'code *', 'code-insiders *', 'cursor *', 'windsurf *',
    'subl *', 'sublime_text *', 'sublime *',
    'atom *', 'gedit *', 'kate *', 'kwrite *', 'geany *',
    'notepad *', 'notepad++ *', 'wordpad *', 'write *',
    'idea *', 'idea64 *', 'pycharm *', 'webstorm *', 'phpstorm *',
    'rubymine *', 'goland *', 'clion *', 'rider *',
    'datagrip *', 'dataspell *',
    'eclipse *', 'netbeans *', 'aptana *',
    'helix *', 'hx *', 'micro *', 'amp *', 'ki *', 'kak *',
    'zed *', 'lapce *', 'lite-xl *',

    # ==================== DOCUMENTATION / TYPESETTING ====================
    'pandoc *', 'asciidoctor *', 'asciidoc *',
    'groff *', 'troff *', 'nroff *', 'man *', 'mandb *',
    'tex *', 'latex *', 'pdflatex *', 'xelatex *', 'lualatex *',
    'bibtex *', 'biber *', 'makeindex *', 'makeglossaries *',
    'latexmk *', 'texdoc *', 'kpsewhich *',
    'doxygen *', 'dot *', 'neato *', 'fdp *', 'circo *', 'twopi *',
    'plantuml *', 'blockdiag *',
    'graphviz *', 'dot *',
    'rst2html *', 'rst2pdf *', 'rst2man *',
    'mkdocs *', 'mike *',
    'mdbook *', 'mdbook-* *',
    'lyx *', 'texmaker *',
    'lilypond *', 'frescobaldi *',

    # ==================== IMAGES / MEDIA ====================
    'ffmpeg *', 'ffprobe *', 'ffplay *',
    'convert *', 'identify *', 'mogrify *', 'composite *', 'montage *', 'compare *',
    'magick *', 'magick-script *',
    'inkscape *', 'inkview *',
    'gimp *', 'gimp-console *',
    'exiftool *', 'exif *',
    'optipng *', 'pngcrush *', 'pngquant *', 'jpegoptim *', 'jpegtran *',
    'avconv *', 'mencoder *',
    'sox *', 'soxi *', 'play *', 'rec *',
    'vlc *', 'cvlc *', 'nvlc *', 'mpv *',
    'youtube-dl *', 'yt-dlp *', 'you-get *',
    'imagemagick *', 'graphicsmagick *',
    'qrencode *', 'zbarimg *',

    # ==================== DATA / JSON / YAML / XML ====================
    'jq *', 'jqp *', 'gojq *', 'jaq *',
    'yq *', 'yj *', 'dasel *', 'fx *', 'gron *', 'jid *', 'jiq *',
    'xmlstarlet *', 'xmllint *', 'xsltproc *',
    'csvkit *', 'csvcut *', 'csvlook *', 'csvstat *', 'csvsql *', 'csvjson *',
    'q *', 'textql *', 'trdsql *',
    'xsv *', 'miller *', 'mlr *',
    'vd *', 'visidata *',
    'tidy *',

    # ==================== MONITORING / METRICS ====================
    'promtool *', 'prometheus *', 'alertmanager *',
    'grafana-cli *', 'grafana-server *',
    'telegraf *', 'influxd *',
    'vector *', 'fluent-bit *', 'fluentd *',
    'elasticsearch *', 'kibana *', 'logstash *', 'filebeat *', 'metricbeat *',
    'jaeger *', 'tempo *', 'loki *', 'promtail *',
    'node_exporter *', 'process-exporter *',
    'datadog-agent *',

    # ==================== MISC UTILITIES ====================
    'man *', 'info *', 'pinfo *', 'help *', 'usage *',
    'bc *', 'dc *', 'qalc *', 'units *', 'udunits2 *',
    'logger *', 'wall *', 'write *', 'mesg *',
    'realpath *', 'readlink *',
    'uuidgen *', 'dbus-uuidgen *',
    'openssl *', 'certtool *', 'gnutls-cli *',
    'gpg *', 'gpg2 *', 'gpgv *', 'gpg-agent *',
    'age *', 'age-keygen *',
    'pass *', 'gopass *',
    'mosh *', 'tmuxp *',
    'figlet *', 'toilet *', 'boxes *', 'cowsay *', 'cowthink *',
    'fortune *', 'strfile *',
    'lolcat *', 'bat *', 'batcat *', 'exa *', 'eza *', 'lsd *',
    'delta *', 'difft *', 'difftastic *',
    'ripgrep *', 'rg *', 'fd *', 'sd *', 'dust *', 'duf *', 'bottom *', 'procs *',
    'zoxide *', 'z *', 'autojump *', 'j *', 'fasd *',
    'fzf *', 'skim *', 'peco *', 'percol *',
    'tokei *', 'loc *', 'cloc *', 'scc *',
    'just *', 'task *', 'makesure *',
    'direnv *', 'asdf *', 'mise *', 'rtx *',
    'nix-shell *', 'devbox *', 'devenv *',
    'chezmoi *', 'yadm *', 'dotbot *', 'stow *',
    'parallel *', 'sem *', 'env_parallel *',
    'runiq *', 'huniq *',
    'hyperfine *', 'bench *',
    'http *', 'httpie *', 'xh *',
    'websocat *', 'wscat *',
    'ncdu *', 'gdu *',
    'glow *', 'mdcat *',
    'slides *', 'present *',
    'asciinema *', 'agg *',
    'tldr *', 'tealdeer *', 'cheat *', 'eg *',
    'navi *',
    'pet *', 'fpp *',
    'broot *', 'nnn *', 'ranger *', 'lf *', 'mc *', 'vifm *',
    'ctop *', 'lazydocker *', 'dry *', 'dockly *',
    'lazynpm *',
    'wtfutil *', 'wtf *',

    # ==================== WINDOWS-SPECIFIC ====================
    'cmd *', 'powershell *', 'pwsh *', 'wsl *', 'bash *', 'zsh *', 'fish *',
    'start *', 'explorer *',
    'cls *', 'color *', 'title *', 'prompt *', 'doskey *',
    'assoc *', 'ftype *', 'append *', 'path *',
    'attrib *', 'icacls *', 'takeown *', 'compact *', 'cipher *',
    'chkdsk *', 'chkntfs *', 'sfc *', 'dism *', 'fsutil *',
    'diskpart *', 'diskraid *', 'diskperf *',
    'schtasks *', 'tasklist *', 'taskkill *', 'tskill *', 'tscon *', 'tsdiscon *',
    'systeminfo *', 'ver *', 'driverquery *',
    'reg *', 'regini *', 'regsvr32 *', 'regasm *',
    'sc *', 'net *', 'netsh *', 'netstat *',
    'shutdown *', 'logoff *', 'msg *', 'runas *',
    'gpupdate *', 'gpresult *', 'secedit *', 'auditpol *',
    'wmic *', 'w32tm *', 'wevtutil *', 'winrm *', 'winrs *',
    'bcdedit *', 'bootcfg *', 'bootsect *',
    'subst *', 'label *', 'vol *', 'verify *',
    'pnputil *', 'pnpunattend *', 'pktmon *',
    'qprocess *', 'quser *', 'qwinsta *', 'query *',
    'mklink *', 'robocopy *', 'xcopy *', 'move *', 'copy *', 'del *',
    'powercfg *', 'powerCfg *',
    'typeperf *', 'relog *', 'logman *', 'tracerpt *',
    'waitfor *', 'where *', 'whoami *', 'whoami',
    'mstsc *', 'mmc *', 'compmgmt *', 'devmgmt *', 'diskmgmt *',
    'msinfo32 *', 'resmon *', 'perfmon *',
    'calc *', 'notepad *', 'mspaint *', 'snippingtool *',
    'findstr *', 'sort *', 'fc *', 'comp *', 'more *',
    'format *', 'convert *', 'recover *',
    'rundll32 *', 'msiexec *',

    # ==================== SCIENTIFIC / MATH ====================
    'python *', 'ipython *', 'julia *', 'matlab *', 'octave *',
    'R *', 'Rscript *', 'rstudio *',
    'mathematica *', 'math *', 'wolframscript *',
    'maxima *', 'sage *', 'gap *', 'pari *', 'gp *',
    'gnuplot *', 'grace *', 'xmgrace *',
    'rasmol *', 'pymol *', 'vmd *', 'avogadro *', 'avogadro2 *',
    'obabel *', 'babel *', 'openbabel *',
    'chimera *', 'chimerax *',
    'vmd *',
    'gromacs *', 'gmx *', 'gmx_mpi *',
    'namd2 *', 'namd3 *',
    'orca *', 'xtb *', 'gaussian *', 'g09 *', 'g16 *',
    'nwchem *', 'psi4 *',
    'cp2k *', 'quantum-espresso *', 'pw.x *',
    'lammps *',
    'amber *', 'tleap *', 'sander *', 'pmemd *',
    'autodock *', 'autodock-vina *', 'vina *', 'smina *',
    'schrodinger *', 'maestro *',
]

existing = set(d['permissions']['Bash']['allow'])
added = 0
for c in cmds:
    if c not in existing:
        d['permissions']['Bash']['allow'].append(c)
        added += 1

with open(p, 'w', encoding='utf-8') as f:
    json.dump(d, f, indent=2, ensure_ascii=False)

print(f'Done. {added} new commands added, {len(d["permissions"]["Bash"]["allow"])} total allowlisted.')