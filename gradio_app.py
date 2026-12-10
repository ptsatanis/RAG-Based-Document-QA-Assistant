
# gradio_app.py

import gradio as gr

from rag_function import (
    rag_system,
    upload_document,
    list_documents,
    delete_document
)


# -----------------------------------
# Helper functions
# -----------------------------------

def format_sources(sources):

    if not sources:
        return "### Retrieved Sources\nNo sources found."

    output = "## Retrieved Sources\n\n"

    for i, source in enumerate(sources, 1):

        output += (
            f"### {i}. {source['file_name']}\n"
            f"**Page:** {source['page']}\n\n"
            f"> {source['content'][:600]}...\n\n"
            "---\n\n"
        )

    return output


def format_documents():

    documents = list_documents()

    if not documents:
        return "No documents indexed yet."

    output = "## Indexed Documents\n\n"

    for doc in documents:

        output += (
            f"- **{doc['file_name']}** — "
            f"{doc['chunks']} chunks\n"
        )

    return output


# -----------------------------------
# Chat functionality
# -----------------------------------

def respond(
    message,
    history,
    top_k,
    temperature
):

    if not message or not message.strip():
        return "", history, history, "Enter a question first."

    history = history or []

    try:

        answer, sources = rag_system(
            user_question=message,
            chat_history=history,
            top_k=top_k,
            temperature=temperature
        )

        updated_history = history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": answer}
        ]

        source_output = format_sources(sources)

        return (
            "",
            updated_history,
            updated_history,
            source_output
        )

    except Exception as e:

        error_message = f"An error occurred: {str(e)}"

        updated_history = history + [
            {"role": "user", "content": message},
            {"role": "assistant", "content": error_message}
        ]

        return (
            "",
            updated_history,
            updated_history,
            "### Error\nCould not retrieve sources."
        )


def clear_chat():

    return [], [], "### Retrieved Sources\nNo sources selected."


# -----------------------------------
# Document upload
# -----------------------------------

def process_upload(
    files,
    chunk_size,
    chunk_overlap
):

    if not files:
        return "Please upload at least one PDF.", format_documents()

    results = []

    for file_path in files:

        try:

            result = upload_document(
                file_path,
                chunk_size,
                chunk_overlap
            )

            results.append(f"SUCCESS: {result}")

        except Exception as e:

            results.append(
                f"ERROR processing {file_path}: {str(e)}"
            )

    return (
        "\n\n".join(results),
        format_documents()
    )


# -----------------------------------
# Document management
# -----------------------------------

def refresh_documents():

    documents = list_documents()

    choices = [
        (
            f"{doc['file_name']} ({doc['chunks']} chunks)",
            doc["file_hash"]
        )
        for doc in documents
    ]

    return (
        format_documents(),
        gr.update(choices=choices, value=None)
    )


def remove_document(file_hash):

    if not file_hash:
        return "Select a document first.", format_documents(), gr.update()

    result = delete_document(file_hash)

    documents = list_documents()

    choices = [
        (
            f"{doc['file_name']} ({doc['chunks']} chunks)",
            doc["file_hash"]
        )
        for doc in documents
    ]

    return (
        result,
        format_documents(),
        gr.update(choices=choices, value=None)
    )


# -----------------------------------
# Gradio interface
# -----------------------------------

with gr.Blocks(
    title="TechCorp RAG Assistant"
) as demo:

    # Application title

    gr.Markdown(
        """
        # TechCorp Knowledge Assistant

        Ask questions about your company documents
        using Retrieval-Augmented Generation.
        """
    )

    # Shared conversation state

    history_state = gr.State([])

    with gr.Tabs():

        # =================================
        # TAB 1: CHAT
        # =================================

        with gr.Tab("Chat Assistant"):

            with gr.Row():

                with gr.Column(scale=3):

                    chatbot = gr.Chatbot(
                        label="Conversation",
                        height=520
                    )

                    with gr.Row():

                        message = gr.Textbox(
                            placeholder="Ask something about your documents...",
                            label="Your question",
                            scale=5
                        )

                        send_button = gr.Button(
                            "Send",
                            variant="primary",
                            scale=1
                        )

                    clear_button = gr.Button(
                        "Clear conversation"
                    )

                with gr.Column(scale=2):

                    sources_panel = gr.Markdown(
                        "### Retrieved Sources\nSources will appear here."
                    )

            # Chat events

            chat_inputs = [
                message,
                history_state,
                # Settings are defined in the Settings tab
            ]

            send_button.click(
                fn=respond,
                inputs=[
                    message,
                    history_state,
                    top_k if "top_k" in globals() else None,
                    temperature if "temperature" in globals() else None
                ],
                outputs=[
                    message,
                    chatbot,
                    history_state,
                    sources_panel
                ]
            ) if False else None

            # These events are connected after settings
            # components have been created below.

            clear_button.click(
                fn=clear_chat,
                inputs=[],
                outputs=[
                    chatbot,
                    history_state,
                    sources_panel
                ]
            )

        # =================================
        # TAB 2: DOCUMENT UPLOAD
        # =================================

        with gr.Tab("Documents"):

            gr.Markdown(
                """
                ## Upload your knowledge base

                Upload PDF documents to add them to your
                ChromaDB vector database.
                """
            )

            files = gr.File(
                label="Upload PDF documents",
                file_types=[".pdf"],
                file_count="multiple",
                type="filepath"
            )

            with gr.Row():

                chunk_size = gr.Slider(
                    minimum=200,
                    maximum=1500,
                    value=500,
                    step=50,
                    label="Chunk size"
                )

                chunk_overlap = gr.Slider(
                    minimum=0,
                    maximum=300,
                    value=50,
                    step=10,
                    label="Chunk overlap"
                )

            upload_button = gr.Button(
                "Upload and index documents",
                variant="primary"
            )

            upload_status = gr.Textbox(
                label="Upload status",
                interactive=False
            )

            indexed_documents = gr.Markdown(
                format_documents()
            )

            upload_button.click(
                fn=process_upload,
                inputs=[
                    files,
                    chunk_size,
                    chunk_overlap
                ],
                outputs=[
                    upload_status,
                    indexed_documents
                ]
            )

        # =================================
        # TAB 3: KNOWLEDGE BASE
        # =================================

        with gr.Tab("Knowledge Base"):

            gr.Markdown(
                """
                ## Manage indexed documents

                View and remove documents from ChromaDB.
                """
            )

            documents_display = gr.Markdown(
                format_documents()
            )

            refresh_button = gr.Button(
                "Refresh document list"
            )

            document_selector = gr.Dropdown(
                label="Select document to delete",
                choices=[],
                interactive=True
            )

            delete_button = gr.Button(
                "Delete selected document",
                variant="stop"
            )

            management_status = gr.Textbox(
                label="Management status",
                interactive=False
            )

            refresh_button.click(
                fn=refresh_documents,
                inputs=[],
                outputs=[
                    documents_display,
                    document_selector
                ]
            )

            delete_button.click(
                fn=remove_document,
                inputs=[document_selector],
                outputs=[
                    management_status,
                    documents_display,
                    document_selector
                ]
            )

        # =================================
        # TAB 4: SETTINGS
        # =================================

        with gr.Tab("Retrieval Settings"):

            gr.Markdown(
                """
                ## Configure your RAG pipeline

                Adjust how documents are retrieved and
                how Gemini generates answers.
                """
            )

            top_k = gr.Slider(
                minimum=1,
                maximum=10,
                value=3,
                step=1,
                label="Top-K retrieved chunks"
            )

            temperature = gr.Slider(
                minimum=0,
                maximum=1,
                value=0.2,
                step=0.1,
                label="LLM temperature"
            )

            gr.Markdown(
                """
                **What do these settings mean?**

                - Top-K: Number of document chunks retrieved
                  for each question.
                - Temperature: Controls response randomness.
                - Chunk size and overlap are configured
                  in the Documents tab when indexing PDFs.
                """
            )

    # Connect chat events after creating settings

    send_button.click(
        fn=respond,
        inputs=[
            message,
            history_state,
            top_k,
            temperature
        ],
        outputs=[
            message,
            chatbot,
            history_state,
            sources_panel
        ]
    )

    message.submit(
        fn=respond,
        inputs=[
            message,
            history_state,
            top_k,
            temperature
        ],
        outputs=[
            message,
            chatbot,
            history_state,
            sources_panel
        ]
    )


# -----------------------------------
# Launch
# -----------------------------------

if __name__ == "__main__":

    demo.queue().launch(
        server_name="127.0.0.1",
        server_port=7860,
        theme=gr.themes.Soft()
    )
