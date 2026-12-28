/*
 * The Python module of the plugin. Importing it loads the shared object, which registers the 5002 service factory
 * (the eAutoInitPtr in serviceext3.cpp).
 */

bool ext3ServiceAvailable();

static PyObject *available(PyObject *, PyObject *)
{
	return PyBool_FromLong(ext3ServiceAvailable());
}

static PyMethodDef serviceext3Methods[] =
{
	{"available", available, METH_NOARGS, "True if the 5002 services are played by this plugin"},
	{NULL, NULL, 0, NULL}
};

static struct PyModuleDef moduledef = {
	PyModuleDef_HEAD_INIT,
	"serviceext3",       /* m_name */
	"serviceext3",       /* m_doc */
	-1,                  /* m_size */
	serviceext3Methods,  /* m_methods */
	NULL,                /* m_reload */
	NULL,                /* m_traverse */
	NULL,                /* m_clear */
	NULL,                /* m_free */
};

PyMODINIT_FUNC PyInit_serviceext3(void)
{
	return PyModule_Create(&moduledef);
}
