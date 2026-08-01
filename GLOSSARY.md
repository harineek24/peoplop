# Glossary

Running list of terms, added the first time each one comes up. Plain-language definitions, not textbook ones.

## From `backend/database.py`

**Database engine** — In SQLAlchemy, the `engine` is the object that knows *how* to talk to a specific database (what driver to use, what file/server to connect to). It doesn't hold a connection open by default — it's more like a factory that hands out connections on demand.

**SQLite** — A database engine that stores the entire database as a single file on disk (here, `employees.db`). No separate server process to install or run — unlike Postgres/MySQL, which need a background server. Great for small apps, prototypes, and learning; not what you'd use for a production app with many concurrent writers.

**ORM (Object-Relational Mapper)** — A library that lets you interact with database tables using Python classes and objects instead of writing raw SQL strings by hand. SQLAlchemy is the ORM we're using. You'll still write raw SQL for one endpoint later (Step 4), so you can compare both styles directly.

**Session** — A "workspace" or staging area for talking to the database. You use a session to add, query, or delete rows, and it tracks changes so it can send them to the database together (e.g., on `commit()`). Roughly: engine = the road to the database, session = the car you actually take the trip in.

**`sessionmaker`** — A factory function that configures *how* sessions get created (e.g., "don't auto-commit changes, don't auto-flush pending changes"). Calling `SessionLocal()` later actually produces a new session using those settings.

**Declarative Base** — A base class (created by `declarative_base()`) that our future table models (Step 2, `Employee`) will inherit from. Inheriting from `Base` is what tells SQLAlchemy "this Python class represents a database table."

**Connection pool** — Opening a database connection is relatively expensive, so SQLAlchemy keeps a small pool of open connections ready to reuse instead of opening/closing one every time. The `engine` manages this pool.

**`check_same_thread=False`** — A SQLite-specific safety switch. By default, SQLite connections refuse to be used by any thread other than the one that created them. FastAPI can handle a single request across different threads, so we turn this check off. It's specific to SQLite — you would never see this option for Postgres or MySQL.

**Generator function / `yield`** — A function that uses `yield` instead of `return` pauses and hands back a value, but keeps its local state alive so it can resume later. `get_db()` yields a session, and after whoever called it is done, execution resumes after the `yield` and runs `db.close()`. This shape (setup → yield → teardown) is exactly what FastAPI's dependency injection system expects — more on this in Step 4 when we use `Depends(get_db)`.

**`try`/`finally`** — Guarantees the code in `finally` runs even if an error happens in between. Here it guarantees `db.close()` always runs, so a crashed request can't leak an open database connection.

## From `backend/models.py`

**ORM model vs. Pydantic schema** — Two different classes that both describe "an employee," but for different jobs. The SQLAlchemy class (`Employee`) describes the *database table* — how the data is stored on disk. The Pydantic class (`EmployeeOut`) describes the *API contract* — the exact shape of JSON a client is allowed to see. Keeping them separate means you can change what an API response looks like without touching the database, or vice versa.

**Primary key** — The column a database uses to uniquely identify each row (and typically indexes automatically). Here we use `employee_number`, a value that already exists in the source data.

**Natural key vs. surrogate key** — A natural key is a real-world value that happens to already be unique (like `employee_number`). A surrogate key is an artificial one you generate yourself, usually an auto-incrementing `id`, used when you can't fully trust a "real" value to stay unique forever. Both are common; which to use is a real design decision.

**Index** — A separate, sorted lookup structure the database maintains alongside a table so it can find matching rows quickly (e.g., "all employees in Sales") instead of scanning every row. Speeds up reads that filter/search on that column, at the cost of extra storage and slightly slower writes.

**`nullable=False`** — Tells the database itself to reject any row that's missing a value for that column, as a safety net independent of whatever validation the application code does.

**API (Application Programming Interface)** — A defined way for one program to ask another program to do something or hand over data. A *web API* specifically listens for messages over a network and replies with structured data (as opposed to a website, which replies with an HTML page meant for human eyes).

**Request** — A message sent *to* a server: which URL, which "verb" (`GET` to fetch data, `POST` to create something, etc.), and optionally a body of data.

**Response** — What the server sends *back*: a status code (e.g. `200` OK, `404` Not Found) plus, usually, a body of data.

**Endpoint** — A specific URL path a server has been programmed to respond to (e.g. `/employees`), tied to one Python function that handles it.

**JSON (JavaScript Object Notation)** — A plain-text data format that looks like nested Python dicts/lists (`{"age": 30, "department": "Sales"}`). The standard format API responses are sent in.

**`from_attributes=True` (Pydantic)** — By default Pydantic builds a model from a dict (`{"age": 30}`). SQLAlchemy objects aren't dicts — you read their data via attributes (`employee.age`). This setting tells Pydantic "it's fine to pull data off an object's attributes, not just dict keys." (Called `orm_mode` in Pydantic v1 — same idea, renamed.)
