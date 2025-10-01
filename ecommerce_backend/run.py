'''
PS C:\Users\sc\Desktop\ecommerce_backend> uvicorn app.main:app --reload
>> 
INFO:     Will watch for changes in these directories: ['C:\\Users\\sc\\Desktop\\ecommerce_backend']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [21488] using StatReload
Process SpawnProcess-1:
Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 946, in import_email_validator
    import email_validator
ModuleNotFoundError: No module named 'email_validator'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 313, in _bootstrap      
    self.run()
    ~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
    ~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 195, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 118, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\base_events.py", line 725, in run_until_complete  
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 71, in serve       
    await self._serve(sockets)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 78, in _serve      
    config.load()
    ~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\config.py", line 436, in load       
    self.loaded_app = import_from_string(self.app)
                      ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "C:\Users\sc\Desktop\ecommerce_backend\app\main.py", line 2, in <module>
    from app.api import user
  File "C:\Users\sc\Desktop\ecommerce_backend\app\api\user.py", line 16, in <module>
    from app.schemas.user import UserCreate, UserResponse
  File "C:\Users\sc\Desktop\ecommerce_backend\app\schemas\user.py", line 3, in <module>
    class UserBase(BaseModel):
    ...<2 lines>...
        is_active: bool = True
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 237, in __new__
    complete_model_class(
    ~~~~~~~~~~~~~~~~~~~~^
        cls,
        ^^^^
    ...<3 lines>...
        create_model_module=_create_model_module,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 597, in complete_model_class
    schema = gen_schema.generate_schema(cls)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 711, in generate_schema
    schema = self._generate_schema_inner(obj)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1004, in _generate_schema_inner
    return self._model_schema(obj)
           ~~~~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 837, in _model_schema
    {k: self._generate_md_field_schema(k, v, decorators) for k, v in fields.items()},
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1206, in _generate_md_field_schema
    common_field = self._common_field_schema(name, field_info, decorators)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1372, in _common_field_schema
    schema = self._apply_annotations(
        source_type,
        annotations + validators_from_decorators,
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2297, in _apply_annotations
    schema = get_inner_schema(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_schema_generation_shared.py", line 83, in __call__
    schema = self._handler(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2276, in inner_handler
    schema = self._generate_schema_from_get_schema_method(obj, source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 900, in _generate_schema_from_get_schema_method
    schema = get_schema(
        source, CallbackGetCoreSchemaHandler(self._generate_schema_inner, self, ref_mode=ref_mode)
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_py    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`

    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_e    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
dantic_core_schema__
    import_email_validator()
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
mail_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`
WARNING:  StatReload detected changes in 'app\models\user.py'. Reloading...
 Process SpawnProcess-2:
Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 946, in import_email_validator
    import email_validator
ModuleNotFoundError: No module named 'email_validator'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 313, in _bootstrap
    self.run()
    ~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
    ~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 195, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 118, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\base_events.py", line 725, in run_until_complete  
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 71, in serve       
    await self._serve(sockets)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 78, in _serve      
    config.load()
    ~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\config.py", line 436, in load       
    self.loaded_app = import_from_string(self.app)
                      ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "C:\Users\sc\Desktop\ecommerce_backend\app\main.py", line 2, in <module>
    from app.api import user
  File "C:\Users\sc\Desktop\ecommerce_backend\app\api\user.py", line 16, in <module>
    from app.schemas.user import UserCreate, UserResponse
  File "C:\Users\sc\Desktop\ecommerce_backend\app\schemas\user.py", line 3, in <module>
    class UserBase(BaseModel):
    ...<2 lines>...
        is_active: bool = True
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 237, in __new__
    complete_model_class(
    ~~~~~~~~~~~~~~~~~~~~^
        cls,
        ^^^^
    ...<3 lines>...
        create_model_module=_create_model_module,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 597, in complete_model_class
    schema = gen_schema.generate_schema(cls)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 711, in generate_schema
    schema = self._generate_schema_inner(obj)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1004, in _generate_schema_inner
    return self._model_schema(obj)
           ~~~~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 837, in _model_schema
    {k: self._generate_md_field_schema(k, v, decorators) for k, v in fields.items()},
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1206, in _generate_md_field_schema
    common_field = self._common_field_schema(name, field_info, decorators)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1372, in _common_field_schema
    schema = self._apply_annotations(
        source_type,
        annotations + validators_from_decorators,
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2297, in _apply_annotations
    schema = get_inner_schema(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_schema_generation_shared.py", line 83, in __call__
    schema = self._handler(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2276, in inner_handler
    schema = self._generate_schema_from_get_schema_method(obj, source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 900, in _generate_schema_from_get_schema_method
    schema = get_schema(
        source, CallbackGetCoreSchemaHandler(self._generate_schema_inner, self, ref_mode=ref_mode)
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`


ImportError: email-validator is not installed, run `pip install pydantic[email]`

ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`





ImportError: email-validator is not installed, run `pip install pydantic[email]`



ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`

ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
















ImportError: email-validator is not installed, run `pip install pydantic[email]`














ImportError: email-validator is not installed, run `pip install pydantic[email]`












ImportError: email-validator is not installed, run `pip install pydantic[email]`









ImportError: email-validator is not installed, run `pip install pydantic[email]`






ImportError: email-validator is not installed, run `pip install pydantic[email]`




ImportError: email-validator is not installed, run `pip install pydantic[email]`


ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
WARNING:  StatReload detected changes in 'app\schemas\user.py'. Reloading...
 Process SpawnProcess-3:
Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 946, in import_email_validator
    import email_validator
ModuleNotFoundError: No module named 'email_validator'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 313, in _bootstrap      
    self.run()
    ~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
    ~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 195, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 118, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\base_events.py", line 725, in run_until_complete  
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 71, in serve       
    await self._serve(sockets)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 78, in _serve      
    config.load()
    ~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\config.py", line 436, in load       
    self.loaded_app = import_from_string(self.app)
                      ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "C:\Users\sc\Desktop\ecommerce_backend\app\main.py", line 2, in <module>
    from app.api import user
  File "C:\Users\sc\Desktop\ecommerce_backend\app\api\user.py", line 16, in <module>
    from app.schemas.user import UserCreate, UserResponse
  File "C:\Users\sc\Desktop\ecommerce_backend\app\schemas\user.py", line 3, in <module>
    class UserCreate(BaseModel):
    ...<2 lines>...
        password: str
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 237, in __new__
    complete_model_class(
    ~~~~~~~~~~~~~~~~~~~~^
        cls,
        ^^^^
    ...<3 lines>...
        create_model_module=_create_model_module,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 597, in complete_model_class
    schema = gen_schema.generate_schema(cls)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 711, in generate_schema
    schema = self._generate_schema_inner(obj)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1004, in _generate_schema_inner
    return self._model_schema(obj)
           ~~~~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 837, in _model_schema
    {k: self._generate_md_field_schema(k, v, decorators) for k, v in fields.items()},
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1206, in _generate_md_field_schema
    common_field = self._common_field_schema(name, field_info, decorators)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1372, in _common_field_schema
    schema = self._apply_annotations(
        source_type,
        annotations + validators_from_decorators,
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2297, in _apply_annotations
    schema = get_inner_schema(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_schema_generation_shared.py", line 83, in __call__
    schema = self._handler(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2276, in inner_handler
    schema = self._generate_schema_from_get_schema_method(obj, source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 900, in _generate_schema_from_get_schema_method
    schema = get_schema(
        source, CallbackGetCoreSchemaHandler(self._generate_schema_inner, self, ref_mode=ref_mode)
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`
WARNING:  StatReload detected changes in 'app\crud\user.py'. Reloading...
 Process SpawnProcess-4:
Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 946, in import_email_validator
    import email_validator
ModuleNotFoundError: No module named 'email_validator'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 313, in _bootstrap      
    self.run()
    ~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
    ~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 195, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 118, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\base_events.py", line 725, in run_until_complete
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 71, in serve       
    await self._serve(sockets)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 78, in _serve      
    config.load()
    ~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\config.py", line 436, in load       
    self.loaded_app = import_from_string(self.app)
                      ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "C:\Users\sc\Desktop\ecommerce_backend\app\main.py", line 2, in <module>
    from app.api import user
  File "C:\Users\sc\Desktop\ecommerce_backend\app\api\user.py", line 16, in <module>
    from app.schemas.user import UserCreate, UserResponse
  File "C:\Users\sc\Desktop\ecommerce_backend\app\schemas\user.py", line 3, in <module>
    class UserCreate(BaseModel):
    ...<2 lines>...
        password: str
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 237, in __new__
    complete_model_class(
    ~~~~~~~~~~~~~~~~~~~~^
        cls,
        ^^^^
    ...<3 lines>...
        create_model_module=_create_model_module,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 597, in complete_model_class
    schema = gen_schema.generate_schema(cls)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 711, in generate_schema
    schema = self._generate_schema_inner(obj)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1004, in _generate_schema_inner
    return self._model_schema(obj)
           ~~~~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 837, in _model_schema
    {k: self._generate_md_field_schema(k, v, decorators) for k, v in fields.items()},
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1206, in _generate_md_field_schema
    common_field = self._common_field_schema(name, field_info, decorators)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1372, in _common_field_schema
    schema = self._apply_annotations(
        source_type,
        annotations + validators_from_decorators,
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2297, in _apply_annotations
    schema = get_inner_schema(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_schema_generation_shared.py", line 83, in __call__
    schema = self._handler(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2276, in inner_handler
    schema = self._generate_schema_from_get_schema_method(obj, source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 900, in _generate_schema_from_get_schema_method
    schema = get_schema(
        source, CallbackGetCoreSchemaHandler(self._generate_schema_inner, self, ref_mode=ref_mode)
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`

ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`


ImportError: email-validator is not installed, run `pip install pydantic[email]`

ImportError: email-validator is not installed, run `pip install pydantic[email]`
ImportError: email-validator is not installed, run `pip install pydantic[email]`
WARNING:  StatReload detected changes in 'app\main.py'. Reloading...
 Process SpawnProcess-5:
Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 946, in import_email_validator
    import email_validator
ModuleNotFoundError: No module named 'email_validator'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 313, in _bootstrap
    self.run()
    ~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\multiprocessing\process.py", line 108, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\_subprocess.py", line 80, in subprocess_started
    target(sockets=sockets)
    ~~~~~~^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 67, in run
    return asyncio.run(self.serve(sockets=sockets))
           ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 195, in run
    return runner.run(main)
           ~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\runners.py", line 118, in run
    return self._loop.run_until_complete(task)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\asyncio\base_events.py", line 725, in run_until_complete  
    return future.result()
           ~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 71, in serve       
    await self._serve(sockets)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\server.py", line 78, in _serve      
    config.load()
    ~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\config.py", line 436, in load       
    self.loaded_app = import_from_string(self.app)
                      ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\uvicorn\importer.py", line 19, in import_from_string
    module = importlib.import_module(module_str)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\importlib\__init__.py", line 88, in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<frozen importlib._bootstrap>", line 1387, in _gcd_import
  File "<frozen importlib._bootstrap>", line 1360, in _find_and_load
  File "<frozen importlib._bootstrap>", line 1331, in _find_and_load_unlocked
  File "<frozen importlib._bootstrap>", line 935, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 1026, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "C:\Users\sc\Desktop\ecommerce_backend\app\main.py", line 2, in <module>
    from app.api import user
  File "C:\Users\sc\Desktop\ecommerce_backend\app\api\user.py", line 16, in <module>
    from app.schemas.user import UserCreate, UserResponse
  File "C:\Users\sc\Desktop\ecommerce_backend\app\schemas\user.py", line 3, in <module>
    class UserCreate(BaseModel):
    ...<2 lines>...
        password: str
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 237, in __new__
    complete_model_class(
    ~~~~~~~~~~~~~~~~~~~~^
        cls,
        ^^^^
    ...<3 lines>...
        create_model_module=_create_model_module,
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_model_construction.py", line 597, in complete_model_class
    schema = gen_schema.generate_schema(cls)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 711, in generate_schema
    schema = self._generate_schema_inner(obj)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1004, in _generate_schema_inner
    return self._model_schema(obj)
           ~~~~~~~~~~~~~~~~~~^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 837, in _model_schema
    {k: self._generate_md_field_schema(k, v, decorators) for k, v in fields.items()},
        ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1206, in _generate_md_field_schema
    common_field = self._common_field_schema(name, field_info, decorators)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 1372, in _common_field_schema
    schema = self._apply_annotations(
        source_type,
        annotations + validators_from_decorators,
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2297, in _apply_annotations
    schema = get_inner_schema(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_schema_generation_shared.py", line 83, in __call__
    schema = self._handler(source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 2276, in inner_handler
    schema = self._generate_schema_from_get_schema_method(obj, source_type)
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\_internal\_generate_schema.py", line 900, in _generate_schema_from_get_schema_method
    schema = get_schema(
        source, CallbackGetCoreSchemaHandler(self._generate_schema_inner, self, ref_mode=ref_mode)
    )
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 986, in __get_pydantic_core_schema__
    import_email_validator()
    ~~~~~~~~~~~~~~~~~~~~~~^^
  File "C:\Users\sc\AppData\Local\Programs\Python\Python313\Lib\site-packages\pydantic\networks.py", line 948, in import_email_validator
    raise ImportError('email-validator is not installed, run `pip install pydantic[email]`') from e
ImportError: email-validator is not installed, run `pip install pydantic[email]`

'''

