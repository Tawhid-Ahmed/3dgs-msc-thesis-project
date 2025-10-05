# #
# # Copyright (C) 2023, Inria
# # GRAPHDECO research group, https://team.inria.fr/graphdeco
# # All rights reserved.
# #
# # This software is free for non-commercial, research and evaluation use 
# # under the terms of the LICENSE.md file.
# #
# # For inquiries contact  george.drettakis@inria.fr
# #

# from setuptools import setup
# from torch.utils.cpp_extension import CUDAExtension, BuildExtension
# import os
# os.path.dirname(os.path.abspath(__file__))

# setup(
#     name="diff_gaussian_rasterization",
#     packages=['diff_gaussian_rasterization'],
#     ext_modules=[
#         CUDAExtension(
#             name="diff_gaussian_rasterization._C",
#             sources=[
#             "cuda_rasterizer/rasterizer_impl.cu",
#             "cuda_rasterizer/forward.cu",
#             "cuda_rasterizer/backward.cu",
#             "rasterize_points.cu",
#             "ext.cpp"],
#             #extra_compile_args={"nvcc": ["-I" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "third_party/glm/")]})
#             ### To fix illegal memory issue
#             extra_compile_args={"nvcc": ["-Xcompiler", "-fno-gnu-unique","-I" + os.path.join(os.path.dirname(os.path.abspath(__file__)), "third_party/glm/")]})
#         ],
#     cmdclass={
#         'build_ext': BuildExtension
#     }
# )

#
# Copyright (C) 2023, Inria
# GRAPHDECO research group, https://team.inria.fr/graphdeco
# All rights reserved.
#
# This software is free for non-commercial, research and evaluation use 
# under the terms of the LICENSE.md file.
#
# For inquiries contact  george.drettakis@inria.fr
#

# import os
# from setuptools import setup
# # from torch.utils.cpp_extension import CUDAExtension, BuildExtension
# from torch.utils.cpp_extension import include_paths, library_paths
# # Get the absolute path of the current directory
# here = os.path.dirname(os.path.abspath(__file__))

# # Path to GLM headers
# glm_include = os.path.join(here, "third_party", "glm")

# # List of CUDA/C++ source files
# sources = [
#     os.path.join("cuda_rasterizer", "rasterizer_impl.cu"),
#     os.path.join("cuda_rasterizer", "forward.cu"),
#     os.path.join("cuda_rasterizer", "backward.cu"),
#     "rasterize_points.cu",
#     "ext.cpp"
# ]

# # Extra compiler arguments for NVCC
# # -Xcompiler -fno-gnu-unique fixes illegal memory issues on some GCC versions
# extra_compile_args = {
#         'cxx': ['-O2'],
#     "nvcc": [
#         '-O2', '-allow-unsupported-compiler',
#         "-Xcompiler", "-fno-gnu-unique",
#         "-I" + glm_include,
#         # You can optionally specify GPU architecture here:
#         # "-arch=sm_75"
#     ]
# }

# # setup(
# #     name="diff_gaussian_rasterization",
# #     packages=['diff_gaussian_rasterization'],  # Python module folder
# #     ext_modules=[
# #         CUDAExtension(
# #             name="diff_gaussian_rasterization._C",  # Extension module name
# #             sources=sources,
# #             extra_compile_args=extra_compile_args
# #         )
# #     ],
# #     cmdclass={
# #         'build_ext': BuildExtension
# #     },
# # )
# setup(
#     name="diff_gaussian_rasterization",
#     packages=['diff_gaussian_rasterization'],
#     ext_modules=[
#         CUDAExtension(
#             name="diff_gaussian_rasterization._C",
#             sources=sources,
#             include_dirs=[
#                 glm_include,
#                 *include_paths(),   # torch core includes
#             ],
#             library_dirs=library_paths(),
#             extra_compile_args=extra_compile_args
#         )
#     ],
#     cmdclass={'build_ext': BuildExtension},
# )
import os
from setuptools import setup
from torch.utils.cpp_extension import CUDAExtension, BuildExtension, include_paths, library_paths

# Get the absolute path of the current directory
here = os.path.dirname(os.path.abspath(__file__))

# Path to GLM headers
glm_include = os.path.join(here, "third_party", "glm")

# List of CUDA/C++ source files
sources = [
    os.path.join("cuda_rasterizer", "rasterizer_impl.cu"),
    os.path.join("cuda_rasterizer", "forward.cu"),
    os.path.join("cuda_rasterizer", "backward.cu"),
    "rasterize_points.cu",
    "ext.cpp"
]

# Extra compiler arguments for NVCC
extra_compile_args = {
    'cxx': ['-O2'],
    'nvcc': [
        '-O2', '-allow-unsupported-compiler',
        "-Xcompiler", "-fno-gnu-unique",
        "-I" + glm_include,
        # optionally: "-arch=sm_75"
    ]
}

setup(
    name="diff_gaussian_rasterization",
    packages=['diff_gaussian_rasterization'],
    ext_modules=[
        CUDAExtension(
            name="diff_gaussian_rasterization._C",
            sources=sources,
            include_dirs=[
                glm_include,
                *include_paths(),   # Torch headers
            ],
            library_dirs=library_paths(),
            extra_compile_args=extra_compile_args
        )
    ],
    cmdclass={'build_ext': BuildExtension},
)
