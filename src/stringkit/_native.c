/*
 * stringkit._native — implementações em C de funções de string
 * sensíveis a desempenho.
 *
 * Compilado contra a Limited API (Stable ABI / abi3): uma única
 * wheel cp39-abi3 funciona em CPython 3.9 e superior.
 */

#define Py_LIMITED_API 0x03090000

#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include <limits.h>
#include <stdlib.h>
#include <string.h>


static inline int min3_int(int a, int b, int c) {
    int m = a < b ? a : b;
    return m < c ? m : c;
}


/* ---------- levenshtein(a, b) -> int ---------- */

static PyObject *
sk_levenshtein(PyObject *self, PyObject *args)
{
    PyObject *a_obj;
    PyObject *b_obj;

    if (!PyArg_ParseTuple(args, "UU:levenshtein", &a_obj, &b_obj)) {
        return NULL;
    }

    Py_ssize_t la = PyUnicode_GetLength(a_obj);
    Py_ssize_t lb = PyUnicode_GetLength(b_obj);
    if (la < 0 || lb < 0) return NULL;

    if (la == 0) return PyLong_FromSsize_t(lb);
    if (lb == 0) return PyLong_FromSsize_t(la);

    /* Garante que `b` é o menor para ocupar menos memória. */
    if (la < lb) {
        PyObject *tmp = a_obj; a_obj = b_obj; b_obj = tmp;
        Py_ssize_t t = la; la = lb; lb = t;
    }

    if (lb > (Py_ssize_t)((INT_MAX / 2) - 1)) {
        PyErr_SetString(PyExc_OverflowError, "string too long for levenshtein");
        return NULL;
    }

    /* Pré-carrega ambas as strings em buffers Py_UCS4: o loop interno
       executa O(la*lb) leituras, e PyUnicode_ReadChar tem custo bem
       maior que indexar um array C. */
    Py_UCS4 *abuf = (Py_UCS4 *)PyMem_Malloc((size_t)la * sizeof(Py_UCS4));
    Py_UCS4 *bbuf = (Py_UCS4 *)PyMem_Malloc((size_t)lb * sizeof(Py_UCS4));
    size_t row_bytes = (size_t)(lb + 1) * sizeof(int);
    int *prev = (int *)PyMem_Malloc(row_bytes);
    int *curr = (int *)PyMem_Malloc(row_bytes);
    if (abuf == NULL || bbuf == NULL || prev == NULL || curr == NULL) {
        PyMem_Free(abuf); PyMem_Free(bbuf);
        PyMem_Free(prev); PyMem_Free(curr);
        return PyErr_NoMemory();
    }
    for (Py_ssize_t i = 0; i < la; i++) {
        abuf[i] = PyUnicode_ReadChar(a_obj, i);
    }
    for (Py_ssize_t j = 0; j < lb; j++) {
        bbuf[j] = PyUnicode_ReadChar(b_obj, j);
    }

    for (Py_ssize_t j = 0; j <= lb; j++) {
        prev[j] = (int)j;
    }

    for (Py_ssize_t i = 1; i <= la; i++) {
        curr[0] = (int)i;
        Py_UCS4 ca = abuf[i - 1];
        for (Py_ssize_t j = 1; j <= lb; j++) {
            Py_UCS4 cb = bbuf[j - 1];
            int cost = (ca == cb) ? 0 : 1;
            int insert = curr[j - 1] + 1;
            int delete_ = prev[j] + 1;
            int substitute = prev[j - 1] + cost;
            curr[j] = min3_int(insert, delete_, substitute);
        }
        int *tmp = prev; prev = curr; curr = tmp;
    }

    int result = prev[lb];
    PyMem_Free(abuf);
    PyMem_Free(bbuf);
    PyMem_Free(prev);
    PyMem_Free(curr);
    return PyLong_FromLong(result);
}


/* ---------- hamming(a, b) -> int ---------- */

static PyObject *
sk_hamming(PyObject *self, PyObject *args)
{
    PyObject *a_obj;
    PyObject *b_obj;

    if (!PyArg_ParseTuple(args, "UU:hamming", &a_obj, &b_obj)) {
        return NULL;
    }

    Py_ssize_t la = PyUnicode_GetLength(a_obj);
    Py_ssize_t lb = PyUnicode_GetLength(b_obj);
    if (la < 0 || lb < 0) return NULL;

    if (la != lb) {
        PyErr_SetString(PyExc_ValueError,
                        "hamming distance requires equal-length strings");
        return NULL;
    }

    Py_ssize_t distance = 0;
    for (Py_ssize_t i = 0; i < la; i++) {
        Py_UCS4 ca = PyUnicode_ReadChar(a_obj, i);
        Py_UCS4 cb = PyUnicode_ReadChar(b_obj, i);
        if (ca != cb) distance++;
    }

    return PyLong_FromSsize_t(distance);
}


/* ---------- count_char(text, ch) -> int ---------- */

static PyObject *
sk_count_char(PyObject *self, PyObject *args)
{
    PyObject *text;
    PyObject *ch;

    if (!PyArg_ParseTuple(args, "UU:count_char", &text, &ch)) {
        return NULL;
    }

    if (PyUnicode_GetLength(ch) != 1) {
        PyErr_SetString(PyExc_ValueError,
                        "ch must be a single character");
        return NULL;
    }

    Py_UCS4 needle = PyUnicode_ReadChar(ch, 0);
    Py_ssize_t len = PyUnicode_GetLength(text);
    if (len < 0) return NULL;

    Py_ssize_t count = 0;
    for (Py_ssize_t i = 0; i < len; i++) {
        if (PyUnicode_ReadChar(text, i) == needle) {
            count++;
        }
    }

    return PyLong_FromSsize_t(count);
}


/* ---------- reverse(text) -> str ---------- */

static PyObject *
sk_reverse(PyObject *self, PyObject *arg)
{
    if (!PyUnicode_Check(arg)) {
        PyErr_SetString(PyExc_TypeError, "reverse expects a str");
        return NULL;
    }

    Py_ssize_t len = PyUnicode_GetLength(arg);
    if (len < 0) return NULL;
    if (len <= 1) {
        Py_INCREF(arg);
        return arg;
    }

    /* PyUnicode_New não faz parte da Limited API em 3.9. Construímos a
       string reversa codificando cada codepoint em UTF-8 e entregando a
       PyUnicode_FromStringAndSize (que está na Limited API). Pior caso:
       4 bytes por codepoint. */
    char *buf = (char *)PyMem_Malloc((size_t)len * 4);
    if (buf == NULL) return PyErr_NoMemory();

    Py_ssize_t out_len = 0;
    for (Py_ssize_t i = len - 1; i >= 0; i--) {
        Py_UCS4 c = PyUnicode_ReadChar(arg, i);
        if (c == (Py_UCS4)-1 && PyErr_Occurred()) {
            PyMem_Free(buf);
            return NULL;
        }
        if (c < 0x80) {
            buf[out_len++] = (char)c;
        } else if (c < 0x800) {
            buf[out_len++] = (char)(0xC0 | (c >> 6));
            buf[out_len++] = (char)(0x80 | (c & 0x3F));
        } else if (c < 0x10000) {
            buf[out_len++] = (char)(0xE0 | (c >> 12));
            buf[out_len++] = (char)(0x80 | ((c >> 6) & 0x3F));
            buf[out_len++] = (char)(0x80 | (c & 0x3F));
        } else {
            buf[out_len++] = (char)(0xF0 | (c >> 18));
            buf[out_len++] = (char)(0x80 | ((c >> 12) & 0x3F));
            buf[out_len++] = (char)(0x80 | ((c >> 6) & 0x3F));
            buf[out_len++] = (char)(0x80 | (c & 0x3F));
        }
    }

    PyObject *out = PyUnicode_FromStringAndSize(buf, out_len);
    PyMem_Free(buf);
    return out;
}


/* ---------- module setup ---------- */

static PyMethodDef sk_methods[] = {
    {"levenshtein", sk_levenshtein, METH_VARARGS,
     "levenshtein(a, b) -> int\n\nCompute Levenshtein edit distance."},
    {"hamming", sk_hamming, METH_VARARGS,
     "hamming(a, b) -> int\n\nCompute Hamming distance (equal length required)."},
    {"count_char", sk_count_char, METH_VARARGS,
     "count_char(text, ch) -> int\n\nCount occurrences of single char `ch`."},
    {"reverse", sk_reverse, METH_O,
     "reverse(text) -> str\n\nReturn the string reversed."},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef sk_module = {
    PyModuleDef_HEAD_INIT,
    "stringkit._native",
    "Native (C) implementations of stringkit hot paths.",
    -1,
    sk_methods,
    NULL, NULL, NULL, NULL
};

PyMODINIT_FUNC
PyInit__native(void)
{
    return PyModule_Create(&sk_module);
}
