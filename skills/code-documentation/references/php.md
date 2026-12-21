# PHP and Laravel

Prefer native declarations for what they express. Add PHPDoc when it narrows a collection, describes an exception or explains observable behavior. For instance, list<int> implies contiguous keys from zero: check that the query result really has them. Document units, absence, ordering and side effects if material. Do not mirror a boolean expression when the underlying business meaning is unknown. Preserve analyzer annotations, framework metadata and ORM conventions. Never infer transactionality or eager loading from a method name.
