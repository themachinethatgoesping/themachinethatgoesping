# SPDX-FileCopyrightText: 2022 - 2023 Peter Urban, Ghent University
#
# SPDX-License-Identifier: CC0-1.0

# --- Project ---
# Define project meta data
project(
  'themachinethatgoesping',
  'cpp',
  license: 'MPL-2.0',

  version: '0.38.1.dev1',
  default_options: ['warning_level=0', 'buildtype=release', 'cpp_std=c++26', 'b_lto=true', 'b_lto_mode=thin'],
  meson_version: '>=1.8.1' #there is a problem with meson 1.8.0 so just use a higher version
)
# Set-Item -Path Env:\CXX -Value 'sccache clang-cl'
projectnamespace = 'themachinethatgoesping'

# --- Link-time optimization (LTO) -------------------------------------------
# LTO is ON by default. The heavy lifting is done by meson's built-in b_lto /
# b_lto_mode=thin (set in default_options above): ThinLTO for clang & clang-cl,
# -flto=auto for gcc, the matching LTO archiver (gcc-ar / llvm-ar), and
# parallelism via the standard `b_lto_threads` option (0 = auto).
#
# Two switches:
#   * use_lto   (master) - `-Duse_lto=false` turns LTO off entirely (a trailing
#                -fno-lto overrides the -flto injected by b_lto, which meson
#                cannot unset from here).
#   * lto_cache - when true (default) we additionally keep a *persistent*
#                incremental LTO cache next to the build directory
#                (<repo>/lto_cache, i.e. a sibling of builddir/pybuild/b) so
#                re-links are fast across local rebuilds: gcc's -flto-incremental
#                (gcc >= 15) and clang/clang-cl's ThinLTO cache. Set
#                `-Dlto_cache=false` to keep LTO but skip the cache - this is what
#                CI uses (a fresh runner never benefits from the cache, and it
#                avoids persisting/uploading a multi-GB directory).
#
# Only the top-level project may set project-wide (global) compiler/linker
# arguments, so every subproject guards the same block with
# `not meson.is_subproject()`; the parent project's settings already apply to
# them during the combined build.
if not meson.is_subproject()
  if get_option('use_lto')
    _lto_cc = meson.get_compiler('cpp').get_id()
    # Only wire up the incremental cache when LTO is actually active (b_lto on).
    # An existing build dir configured with b_lto=false keeps LTO off; we must
    # not inject cache flags there.
    if get_option('b_lto') and get_option('lto_cache')
      _lto_cache_dir = import('fs').parent(meson.global_build_root()) / 'lto_cache'
      _lto_threads = get_option('b_lto_threads')
      _lto_link = []
      if _lto_cc == 'gcc'
        # gcc >= 15 incremental LTO; the cache directory must exist beforehand.
        run_command('mkdir', '-p', _lto_cache_dir, check: true)
        _lto_link += '-flto-incremental=' + _lto_cache_dir
      elif _lto_cc == 'clang'
        # ThinLTO cache (lld / ld64 create the directory on demand).
        if host_machine.system() == 'darwin'
          _lto_link += '-Wl,-cache_path_lto,' + _lto_cache_dir
        else
          _lto_link += '-Wl,--thinlto-cache-dir=' + _lto_cache_dir
          if _lto_threads > 0
            _lto_link += '-Wl,--thinlto-jobs=' + _lto_threads.to_string()
          endif
        endif
      elif _lto_cc == 'clang-cl'
        # ThinLTO cache for lld-link (forwarded through the clang-cl driver).
        _lto_link += ['-Xlinker', '/lldltocache:' + _lto_cache_dir]
        if _lto_threads > 0
          _lto_link += ['-Xlinker', '/opt:lldltojobs=' + _lto_threads.to_string()]
        endif
      endif
      if _lto_link.length() > 0
        add_global_link_arguments(_lto_link, language: 'cpp')
        message('LTO enabled (' + _lto_cc + ') with incremental cache: ' + _lto_cache_dir)
      endif
    elif get_option('b_lto')
      message('LTO enabled (' + _lto_cc + '); incremental cache disabled (lto_cache=false)')
    else
      message('use_lto=true but b_lto=false -> LTO inactive; pass -Db_lto=true (the default for a fresh build dir) to enable it')
    endif
  else
    add_global_arguments('-fno-lto', language: 'cpp')
    add_global_link_arguments('-fno-lto', language: 'cpp')
    message('LTO disabled (use_lto=false)')
  endif
endif
# ----------------------------------------------------------------------------

# load themachinethatgoesping projects
module_meta  = subproject('meta', default_options: ['main_project_version=' + meson.project_version(), 'cpp_std=' + get_option('cpp_std')])
module_tools = subproject('tools', default_options: ['cpp_std=' + get_option('cpp_std')])
module_algorithms = subproject('algorithms', default_options: ['cpp_std=' + get_option('cpp_std')])
module_navigation = subproject('navigation', default_options: ['cpp_std=' + get_option('cpp_std')])
module_pingprocessing= subproject('pingprocessing', default_options: ['cpp_std=' + get_option('cpp_std')])
module_echosounders = subproject('echosounders', default_options: ['cpp_std=' + get_option('cpp_std')])
module_widgets= subproject('widgets', default_options: ['cpp_std=' + get_option('cpp_std')])

# python only projects
module_gridding = subproject('gridding', default_options: ['cpp_std=' + get_option('cpp_std')])

# add python files
subdir('python')

# Stub generation using nanobind's native stubgen
# Runs after install since stubgen needs to import the installed module
if get_option('build_pythonmodule').enabled()
    pymod = import('python').find_installation(get_option('python_path'), required: true, pure: false)
    nanobind_dep = dependency('nanobind', version: '>=2.9.1')
    stubgen = nanobind_dep.get_variable('stubgen')
    
    # Generate stubs
    meson.add_install_script(
        pymod,
        stubgen,
        '-m', 'themachinethatgoesping',
        '-r',
        '-O', meson.current_source_dir() / 'python' / 'stubs',
        install_tag: 'python-runtime',
    )
    
    # Fix invalid syntax in generated stubs (numpy.ndarray[dtype=...] etc.)
    meson.add_install_script(
        pymod,
        meson.current_source_dir() / 'python' / 'fix_stubs.py',
        meson.current_source_dir() / 'python' / 'stubs',
        install_tag: 'python-runtime',
    )

    # --- docstring generation (pybind11_mkdoc, driven by Meson) ---
    # Regenerate the per-header .doc.hpp side-car files on demand. Each C++
    # module gets its own target, plus a 'mkdoc' alias that runs them all:
    #   meson compile -C builddir mkdoc-navigation
    #   meson compile -C builddir mkdoc
    # The driver reads the -I/-isystem/-D/-std flags from compile_commands.json
    # and pins libclang to the build's Python environment, so it works with both
    # the fork and upstream pybind11_mkdoc. For verbose output or a single header
    # use the CLI (python/make_pybind_doc.py --help).
    #
    # --target-filter is deliberately broader than --module-root: the headers to
    # document live under src/themachinethatgoesping, but some of them (notably
    # tools_nanobind/*.hpp) #include <nanobind/...>. The nanobind -I/-isystem
    # flags only appear on the nanomodule TUs under src/nanomodule, so we must
    # read the compile flags from the whole src/ tree (library + nanomodule),
    # otherwise libclang fails with "'nanobind/nanobind.h' file not found".
    mkdoc_modules = ['tools', 'navigation', 'algorithms', 'pingprocessing', 'echosounders']
    mkdoc_targets = []
    foreach mod : mkdoc_modules
        mkdoc_targets += run_target(
            'mkdoc-' + mod,
            command: [
                pymod, '-m', 'pybind11_mkdoc.meson_mkdoc',
                '--module-root', meson.current_source_dir() / 'subprojects' / mod / 'src' / 'themachinethatgoesping',
                '--doc-header', meson.current_source_dir() / 'subprojects' / mod / 'src' / 'nanomodule' / 'new_doc_header.hpp',
                '--build-root', meson.global_build_root(),
                '--target-filter', meson.current_source_dir() / 'subprojects' / mod / 'src',
            ],
        )
    endforeach

    alias_target('mkdoc', mkdoc_targets)
endif

 
