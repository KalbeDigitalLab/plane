/**
 * Copyright (c) 2023-present Plane Software, Inc. and contributors
 * SPDX-License-Identifier: AGPL-3.0-only
 * See the LICENSE file for details.
 */

import { KALBE_SOURCE_CODE_URL, WEBSITE_URL } from "@plane/constants";
// assets
import { PlaneLogo } from "@plane/blocks/icons";

type TPoweredBy = {
  disabled?: boolean;
};

export function PoweredBy(props: TPoweredBy) {
  // props
  const { disabled = false } = props;

  if (disabled || !WEBSITE_URL) return null;

  return (
    <div className="fixed right-5 bottom-2.5 !z-[999999] flex items-center gap-2 rounded-sm border border-subtle bg-layer-3 px-2 py-1 shadow-raised-100">
      <a href={WEBSITE_URL} className="flex items-center gap-1" target="_blank" rel="noreferrer noopener">
        <PlaneLogo className="h-3 w-auto text-primary" />
        <div className="text-caption-sm-regular">
          Powered by <span className="font-semibold">Plane Publish</span>
        </div>
      </a>
      {/* Kalbe white-label: AGPL-3.0 source offer */}
      <a
        href={KALBE_SOURCE_CODE_URL}
        className="text-caption-sm-regular text-secondary underline"
        target="_blank"
        rel="noreferrer noopener"
      >
        Source code
      </a>
    </div>
  );
}
