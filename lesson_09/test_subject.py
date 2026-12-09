from sqlalchemy import text

from db import get_session


def test_add_subject():
    session = get_session()
    try:
        session.execute(
            text(
                "INSERT INTO public.subject "
                "(subject_id, subject_title) "
                "VALUES (10000, 'Test Subject')"
            )
        )
        session.commit()

        result = session.execute(
            text(
                "SELECT subject_title FROM public.subject "
                "WHERE subject_id = 10000"
            )
        ).scalar()

        assert result == "Test Subject"
    finally:
        session.execute(
            text(
                "DELETE FROM public.subject "
                "WHERE subject_id = 10000"
            )
        )
        session.commit()
        session.close()


def test_update_subject():
    session = get_session()
    try:
        session.execute(
            text(
                "INSERT INTO public.subject "
                "(subject_id, subject_title) "
                "VALUES (10001, 'Old Subject')"
            )
        )
        session.commit()

        session.execute(
            text(
                "UPDATE public.subject "
                "SET subject_title = 'New Subject' "
                "WHERE subject_id = 10001"
            )
        )
        session.commit()

        result = session.execute(
            text(
                "SELECT subject_title FROM public.subject "
                "WHERE subject_id = 10001"
            )
        ).scalar()

        assert result == "New Subject"
    finally:
        session.execute(
            text(
                "DELETE FROM public.subject "
                "WHERE subject_id = 10001"
            )
        )
        session.commit()
        session.close()


def test_delete_subject():
    session = get_session()
    try:
        session.execute(
            text(
                "INSERT INTO public.subject "
                "(subject_id, subject_title) "
                "VALUES (10002, 'Delete Subject')"
            )
        )
        session.commit()

        session.execute(
            text(
                "DELETE FROM public.subject "
                "WHERE subject_id = 10002"
            )
        )
        session.commit()

        result = session.execute(
            text(
                "SELECT subject_id FROM public.subject "
                "WHERE subject_id = 10002"
            )
        ).scalar()

        assert result is None
    finally:
        session.execute(
            text(
                "DELETE FROM public.subject "
                "WHERE subject_id = 10002"
            )
        )
        session.commit()
        session.close()
