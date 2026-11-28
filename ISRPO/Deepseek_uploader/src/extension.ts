import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
	const disposable = vscode.commands.registerCommand('AI', async () => {
		const editor = vscode.window.activeTextEditor;

		if (!editor) {
			vscode.window.showWarningMessage('No active editor found');
			return;
		}

		const selection = editor.selection;
		const selectedText = editor.document.getText(selection);

		if (!selectedText || selectedText.trim().length === 0) {
			vscode.window.showInformationMessage('No text selected');
			return;
		}

		vscode.window.showInformationMessage(`\${selectedText}`);
		vscode.commands.executeCommand('simpleBrowser.show', 'https://chat.deepseek.com/?q=' + `${selectedText}`);

	});

	context.subscriptions.push(disposable);
}

//code --extensionDevelopmentPath=$(pwd) .



