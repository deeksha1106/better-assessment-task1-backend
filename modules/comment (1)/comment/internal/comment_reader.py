from bson.objectid import ObjectId

from modules.application.common.base_model import BaseModel
from modules.application.common.types import PaginationResult
from modules.comment.errors import CommentNotFoundError
from modules.comment.internal.store.comment_repository import CommentRepository
from modules.comment.internal.comment.import CommentUtil
from modules.comment.types import GetCommentParams, Comment


class CommentReader:
    @staticmethod
    def get_comment(*, params: GetCommentParams) -> Comment:
        task_bson = CommentRepository.collection().find_one(
            {"_id": ObjectId(params.comment_id), "task_id": params.task_id}
        )
        if task_bson is None:
            raise CommentNotFoundError(comment_id=params.comment_id)
        return CommentUtil.convert_comment_bson_to_comment(task_bson)
