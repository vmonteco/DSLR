"""A class to mimic panda's DataFrame."""

# from typing import Tuple

# from . import types as types


# class DataFrame:
#     # Should we add type infos with each header name?
#     headers: Tuple[str, ...]
#     data: Sequence[
#         Tuple[types.DataFrame_Any, ...]
#     ]

#     # Should/Could we make the headers optional?
#     def __init__(self, headers, data, /, *):
#         raise NotImplementedError()

#     # We should make a column accessible by:
#     # - Column.
#     # - List of column names.
#     # - Indice/list of indices ?
#     # - Applying a function to a column? (Like "somefeature__sum"?)
#     def __get__(self, columns: str | slice, rows: id | slice):
#         "Allows to retrieve DataFrame either by slicing or keys."
#         raise NotImplementedError()

#     def order_by(self, : Annotated[
#         str | Sequence[str],
#         (
#             "Either the name of a column, or a list of column name."
#             "Prepending the name with a '-' will reverse the order."
#         )
#     ]) -> Annotated["DataFrame", "A copy with ordered data"]:
#         raise NotImplementedError()

#     # Filter entries/rows.
#     def filter(self, ...) -> "DataFrame":
#         raise NotImplementedError()

#     # Filter columns?
#     def filter_columns(self, ...) -> "DataFrame":
#         raise NotImplementedError()


# def read_csv(csv_file: str | os.PathLike) -> DataFrame:
#     """Create a DataFrame from the data from csv_file."""
#     raise NotImplementedError()
