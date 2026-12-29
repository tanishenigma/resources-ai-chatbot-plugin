from api.config.env_sync import sync_provider_env
from api.config.providers import ProviderDefinition


def test_sync_provider_env_keeps_lines_after_unterminated_managed_block(tmp_path):
    env_path = tmp_path / ".env"
    env_path.write_text(
        "# LiteLLM provider keys - managed\n"
        "OPENAI_API_KEY=secret\n"
        "JENKINS_URL=http://localhost:8080\n",
        encoding="utf-8",
    )
    provider = ProviderDefinition(id="openai", label="OpenAI", model="openai/gpt-4o")

    sync_provider_env([provider], env_path)
    sync_provider_env([provider], env_path)

    lines = env_path.read_text(encoding="utf-8").splitlines()
    assert lines.count("JENKINS_URL=http://localhost:8080") == 1
    assert lines.count("OPENAI_API_KEY=secret") == 1
    assert lines.count("# LiteLLM provider keys - managed") == 1
    assert lines.count("# End LiteLLM provider keys") == 1
