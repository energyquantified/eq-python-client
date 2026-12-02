Authentication
==============

Get your API key from **Settings – API key** on the Energy Quantified
web application.

There are two ways to provide your API key to the API client:

Provide API key in code
-----------------------

Import :py:class:`EnergyQuantified <energyquantified.EnergyQuantified>`
from the library, create a client and supply the API key. The actual API
key is longer than the one provided in this example:

   >>> from energyquantified import EnergyQuantified
   >>> eq = EnergyQuantified(api_key='aaaa-bbbb-cccc-dddd')

*(Optional)* You may check whether or not the API key is valid like so:

   >>> eq.is_api_key_valid()
   True

Load API key from file
----------------------

Create a new text file, let's call it ``eq_api_key.txt`` in this example,
and write the API key to it:

 .. code-block::

   aaaa-bbbb-cccc-dddd

Then you can initialize the client like and provide the API key with a
parameter called **api_key_file**. Make sure to provide the full path
or the relative path to the directory where you run your program from:

   >>> from energyquantified import EnergyQuantified
   >>> eq = EnergyQuantified(api_key_file='eq_api_key.txt')

The last line above should fail with an error if it cannot find or
read the file or if the file is empty.

Once you've authenticated, move on to the next step on how to
:doc:`discover data <../userguide/metadata>`.

-----

Proxies
----------------------

If you need to use a proxy, it can be configured for the entire session in
:py:class:`EnergyQuantified <energyquantified.EnergyQuantified>` by providing
the ``proxies`` parameter with a dictionary of proxies. Example:

   >>> from energyquantified import EnergyQuantified
   >>> proxies = {
   >>>     'http': 'http://10.10.1.10:3128',
   >>>     'https': 'http://10.10.1.10:1080',
   >>> }
   >>> eq = EnergyQuantified(
   >>>     api_key='aaaa-bbbb-cccc-dddd',
   >>>     proxies=proxies, # Supply proxies here
   >>> )

Since the ``requests`` library is used internally in
:py:class:`EnergyQuantified <energyquantified.EnergyQuantified>`, refer to
the `proxies section <https://requests.readthedocs.io/en/latest/user/advanced/#proxies>`_
in their documentation.

-----

Get user details
----------------

If you want to get the details of the user associated with the API key,
you can do so like this:

   >>> eq.user.user()
   <User:
        name="John Doe",
        email="john@acme.org",
        organization=<Organization:
            name="ACME Inc.",
            account_manager=<AccountManager: name="Jane Doe", email="jane.doe@example.com">
        >,
        subscriptions=[
            <Subscription: "Power – Germany", access=PAYING, type=PACKAGE_AREA>,
            <Subscription: "Power – France", access=PAYING, type=PACKAGE_AREA>
        ]
   >

-----


Next step
---------

See how to :doc:`discover data <../userguide/metadata>`.
