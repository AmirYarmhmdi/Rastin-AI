"""CLI for permanently resetting project or workspace data."""

import argparse
import asyncio
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rastin_ai.api.dependencies import (
    _build_project_document_vector_store,
    close_storage_providers,
    get_storage_provider,
)
from rastin_ai.core.config import get_settings
from rastin_ai.database.session import get_session_factory
from rastin_ai.repositories.project_documents import (
    SQLAlchemyProjectDocumentRepository,
)
from rastin_ai.services.project_documents import reset_scoped_data


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="python -m rastin_ai.data_reset",
        description="Permanently remove chat history, attachments, and library files.",
    )
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project-id", type=UUID)
    scope.add_argument("--organization-id", type=UUID)
    parser.add_argument(
        "--confirm",
        required=True,
        help="Type the exact confirmation shown for the selected scope.",
    )
    args = parser.parse_args()
    kind, scope_id = (
        ("PROJECT", args.project_id)
        if args.project_id is not None
        else ("WORKSPACE", args.organization_id)
    )
    expected = f"RESET {kind} {scope_id}"
    if args.confirm != expected:
        parser.error(f"Confirmation must exactly match: {expected}")

    try:
        asyncio.run(_reset(args.project_id, args.organization_id))
    finally:
        asyncio.run(close_storage_providers())
    print(f"Reset complete for {kind.lower()} {scope_id}.")


async def _reset(project_id: UUID | None, organization_id: UUID | None) -> None:
    settings = get_settings()
    storage_provider = get_storage_provider(settings)
    vector_store = _build_project_document_vector_store(settings)
    async with get_session_factory()() as session:
        if organization_id is None:
            organization_id = await _project_organization_id(session, project_id)
        else:
            from rastin_ai.database.models.organization import Organization

            result = await session.execute(
                select(Organization.id).where(Organization.id == organization_id)
            )
            if result.scalar_one_or_none() is None:
                raise SystemExit(f"Workspace not found: {organization_id}")
        repository = SQLAlchemyProjectDocumentRepository(session)
        await reset_scoped_data(
            repository=repository,
            storage_provider=storage_provider,
            vector_store=vector_store,
            organization_id=organization_id,
            project_id=project_id,
        )


async def _project_organization_id(
    session: AsyncSession,
    project_id: UUID | None,
) -> UUID:
    from rastin_ai.database.models.project import Project

    result = await session.execute(
        select(Project.organization_id).where(Project.id == project_id)
    )
    organization_id = result.scalar_one_or_none()
    if organization_id is None:
        raise SystemExit(f"Project not found: {project_id}")
    return organization_id


if __name__ == "__main__":
    main()
