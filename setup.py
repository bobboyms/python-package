from setuptools import Extension, setup

setup(
    ext_modules=[
        Extension(
            name="stringkit._native",
            sources=["src/stringkit/_native.c"],
            optional=False,
            py_limited_api=True,
            define_macros=[("Py_LIMITED_API", "0x03090000")],
        ),
    ],
)
