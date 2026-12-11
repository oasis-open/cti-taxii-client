API Reference
=============

This section of documentation contains information on all of the classes and
functions in the ``taxii2client`` API, as given by the package's docstrings.

The TAXII 2.0 and 2.1 clients verify the server's TLS certificate by default.
For a server that uses a private certificate authority, pass the path to its
CA bundle in ``verify``. The separate ``cert`` parameter supplies a client
certificate when the server requires mutual TLS.

Subpackages
-----------

.. toctree::
   :maxdepth: 4

   taxii2client.v20
   taxii2client.v21

Submodules
----------

taxii2client.common module
**************************

.. automodule:: taxii2client.common
   :members:
   :undoc-members:
   :show-inheritance:

taxii2client.exceptions module
******************************

.. automodule:: taxii2client.exceptions
   :members:
   :undoc-members:
   :show-inheritance:

taxii2client.version module
***************************

.. automodule:: taxii2client.version
   :members:
   :undoc-members:
   :show-inheritance:

Module contents
---------------

.. automodule:: taxii2client
   :members:
   :undoc-members:
   :show-inheritance:
