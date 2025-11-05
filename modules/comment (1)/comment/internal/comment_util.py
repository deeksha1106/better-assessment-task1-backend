from typing import Any

from modules.comment.internal.store.comment_model import CommentModel
from modules.comment.types import Comment


class CommentUtil:
    @staticmethod
    def convert_comment_bson_to_comment(task_bson: dict[str, Any]) -> Comment:
        validated_task_data = CommentModel.from_bson(task_bson)
        return Comment(
            task_id=validated_task_data.task_id,
            id=str(validated_task_data.id),
            comment=validated_task_data.comment,
        )
