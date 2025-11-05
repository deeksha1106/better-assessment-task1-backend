from pymongo.collection import Collection
from pymongo.errors import OperationFailure

from modules.application.repository import ApplicationRepository
from modules.task.internal.store.comment_model import CommentModel
from modules.logger.logger import Logger

COMMENTS_VALIDATION_SCHEMA = {
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["task_id", "comment"],
        "properties": {
            "task_id": {"bsonType": "string"},
            "comment": {"bsonType": "string"},
        },
    }
}


class CommentsRepository(ApplicationRepository):
    collection_name = CommentModel.get_collection_name()

    @classmethod
    def on_init_collection(cls, collection: Collection) -> bool:
        collection.create_index(
            [("task_id", 1)], name="task_id_index", partialFilterExpression={"active": True}
        )

        add_validation_command = {
            "collMod": cls.collection_name,
            "validator": COMMENTS_VALIDATION_SCHEMA,
            "validationLevel": "strict",
        }

        try:
            collection.database.command(add_validation_command)
        except OperationFailure as e:
            if e.code == 26:
                collection.database.create_collection(cls.collection_name, validator=COMMENTS_VALIDATION_SCHEMA)
            else:
                Logger.error(message=f"OperationFailure occurred for collection tasks: {e.details}")
        return True
